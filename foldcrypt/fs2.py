"""FS-2: lossless storage cost of the fold domain.

Pre-registered in ``artifacts/folding-scout/prereg-2026-11-29-fs2.md``.
Question: if a modulo-folding front end stores its folded integer samples,
what does lossless coding cost compared with coding the original, wider-range
quantized signal at the same step size?

Three integer coders share the order-2 linear predictor of :mod:`foldcrypt.fs1`
(least-squares coefficients rounded to Q14):

* **A** codes the original codes ``k``;
* **B** codes the folded codes ``f`` naively (residual not wrapped);
* **C** codes ``f`` with a running unwrap of the history and a residual wrapped
  into ``[-L, L)``; :func:`decode_modular` reproduces ``f`` bit-exactly.

The cost measure is :func:`rice_cost_bits`, a block-adaptive Rice code with a
verbatim escape, plus fixed header bits.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from .fs1 import LPC_SHIFT, _lpc2_coefs, _lpc2_pred

#: residuals per Rice block
RICE_BLOCK = 256
#: largest Rice parameter; field value 31 marks an escape block
RICE_KMAX = 30
RICE_ESCAPE = 31
#: bits of the per-block parameter field and of the escape width field
FIELD_BITS = 5
#: header bits: magic 32 + n 32 + q 64 + a1, a2 (2 x 32)
HEADER_BITS_AB = 192
#: coder C adds L (32) and the offset m0 (32)
HEADER_BITS_C = HEADER_BITS_AB + 64


def wrap(v, half: int):
    """Central integer wrap ``((v + L) mod 2L) - L`` into ``[-L, L)``.

    Works for Python ints and numpy integer arrays; ``half`` is L > 0.
    """
    if half <= 0:
        raise ValueError("half must be positive")
    return (v + half) % (2 * half) - half


def quantize(x: np.ndarray, q: float) -> np.ndarray:
    """Original (unfolded) integer codes ``round(x / q)`` as int64."""
    if not q > 0:
        raise ValueError("q must be positive")
    return np.round(np.asarray(x, dtype=float) / q).astype(np.int64)


def fold_codes(k: np.ndarray, half: int) -> np.ndarray:
    """Ideal integer-domain modulo ADC: fold step exactly ``2 * half`` codes."""
    return wrap(np.asarray(k, dtype=np.int64), half)


def itoh_holds(k: np.ndarray, half: int) -> bool:
    """Itoh condition in codes: ``max |k[n] - k[n-1]| < half``."""
    k = np.asarray(k, dtype=np.int64)
    if k.size < 2:
        return True
    return bool(np.max(np.abs(np.diff(k))) < half)


def fold_count(k: np.ndarray, f: np.ndarray, half: int) -> int:
    """Number of samples where the wrap index ``(k - f) / 2L`` changes."""
    w = (np.asarray(k, dtype=np.int64) - np.asarray(f, dtype=np.int64)) // (2 * half)
    return int(np.count_nonzero(np.diff(w)))


def zigzag(e: np.ndarray) -> np.ndarray:
    """Map signed residuals to non-negative ints: 2e for e >= 0, -2e-1 else."""
    e = np.asarray(e, dtype=np.int64)
    return np.where(e >= 0, 2 * e, -2 * e - 1)


def _bitlen(v: int) -> int:
    return int(v).bit_length()


def _block_choices(z: np.ndarray, block: int) -> list[tuple[int, int, int]]:
    """Per block: (field value, escape width or -1, cost bits)."""
    out = []
    n = z.size
    starts = np.arange(0, n, block)
    if n == 0:
        return out
    lens = np.diff(np.append(starts, n))
    costs = np.empty((RICE_KMAX + 1, starts.size), dtype=np.int64)
    for k in range(RICE_KMAX + 1):
        costs[k] = np.add.reduceat(z >> k, starts) + lens * (1 + k)
    maxz = np.maximum.reduceat(z, starts)
    for j in range(starts.size):
        kbest = int(np.argmin(costs[:, j]))
        rice = FIELD_BITS + int(costs[kbest, j])
        w = _bitlen(int(maxz[j]))
        esc = 2 * FIELD_BITS + w * int(lens[j])
        if w <= 31 and esc < rice:
            out.append((RICE_ESCAPE, w, esc))
        else:
            out.append((kbest, -1, rice))
    return out


def rice_cost_bits(e: np.ndarray, block: int = RICE_BLOCK) -> int:
    """Exact payload bits of the block-adaptive Rice code with escape.

    Each block of ``block`` zigzagged residuals pays a 5-bit field. Field
    0..30 is the Rice parameter k (cost ``1 + k + (z >> k)`` per residual);
    field 31 is an escape: a 5-bit width w then w bits per residual. The
    cheaper option is taken per block. :func:`rice_encode` writes exactly this
    many bits.
    """
    z = zigzag(e)
    return int(sum(c for _, _, c in _block_choices(z, block)))


def rice_encode(e: np.ndarray, block: int = RICE_BLOCK) -> str:
    """Reference bit writer (string of '0'/'1'); slow, for tests only."""
    z = zigzag(e)
    bits: list[str] = []
    for j, (field, w, _c) in enumerate(_block_choices(z, block)):
        bits.append(format(field, "05b"))
        seg = z[j * block : (j + 1) * block]
        if field == RICE_ESCAPE:
            bits.append(format(w, "05b"))
            for v in seg:
                bits.append(format(int(v), f"0{w}b") if w else "")
        else:
            k = field
            for v in seg:
                v = int(v)
                bits.append("1" * (v >> k) + "0")
                if k:
                    bits.append(format(v & ((1 << k) - 1), f"0{k}b"))
    return "".join(bits)


def rice_decode(bits: str, n: int, block: int = RICE_BLOCK) -> np.ndarray:
    """Inverse of :func:`rice_encode` for ``n`` residuals."""
    out: list[int] = []
    pos = 0
    while len(out) < n:
        field = int(bits[pos : pos + 5], 2)
        pos += 5
        m = min(block, n - len(out))
        if field == RICE_ESCAPE:
            w = int(bits[pos : pos + 5], 2)
            pos += 5
            for _ in range(m):
                out.append(int(bits[pos : pos + w], 2) if w else 0)
                pos += w
        else:
            for _ in range(m):
                qn = 0
                while bits[pos] == "1":
                    qn += 1
                    pos += 1
                pos += 1
                r = int(bits[pos : pos + field], 2) if field else 0
                pos += field
                out.append((qn << field) | r)
    z = np.asarray(out, dtype=np.int64)
    return np.where(z % 2 == 0, z // 2, -(z + 1) // 2)


def entropy_bits(e: np.ndarray) -> float:
    """Zero-order empirical entropy of ``e`` times its length (lower bound)."""
    e = np.asarray(e)
    if e.size == 0:
        return 0.0
    _, counts = np.unique(e, return_counts=True)
    p = counts / e.size
    return float(-(counts * np.log2(p)).sum())


def lpc2_residual(k: np.ndarray) -> tuple[np.ndarray, int, int]:
    """FS-1 LPC2 residual of an integer stream: (residual, a1, a2)."""
    k = np.asarray(k, dtype=np.int64)
    a1, a2 = _lpc2_coefs(k)
    e = k.copy()
    if k.size > 2:
        e[2:] = k[2:] - _lpc2_pred(k[1:-1], k[:-2], a1, a2)
    return e, a1, a2


def running_unwrap(f: np.ndarray, half: int) -> np.ndarray:
    """``u[0] = f[0]``, ``u[n] = u[n-1] + wrap(f[n] - f[n-1])``."""
    f = np.asarray(f, dtype=np.int64)
    if f.size == 0:
        return f.copy()
    d = wrap(np.diff(f), half)
    return np.concatenate(([f[0]], f[0] + np.cumsum(d)))


@dataclass
class Modular:
    """Coder-C stream contents (residual and header fields)."""

    e: np.ndarray
    a1: int
    a2: int
    m0: int
    half: int


def encode_modular(f: np.ndarray, half: int) -> Modular:
    """Coder C: running unwrap, offset m0, LPC2 on the unwrapped history,
    residual wrapped into ``[-L, L)``. Sees only the folded codes ``f``."""
    f = np.asarray(f, dtype=np.int64)
    if f.size and (f.min() < -half or f.max() >= half):
        raise ValueError("folded codes must lie in [-L, L)")
    u = running_unwrap(f, half)
    m0 = int(np.round(u.mean() / (2 * half))) if u.size else 0
    u = u - 2 * half * m0
    a1, a2 = _lpc2_coefs(u)
    e = f.copy()
    if f.size > 2:
        p = _lpc2_pred(u[1:-1], u[:-2], a1, a2)
        e[2:] = wrap(f[2:] - p, half)
    return Modular(e=e, a1=a1, a2=a2, m0=m0, half=half)


def decode_modular(m: Modular) -> np.ndarray:
    """Causal decoder for coder C; returns the folded codes bit-exactly."""
    e = [int(v) for v in m.e]
    n = len(e)
    if n == 0:
        return np.zeros(0, dtype=np.int64)
    half, two = m.half, 2 * m.half
    a1, a2, sh, rnd = m.a1, m.a2, LPC_SHIFT, 1 << (LPC_SHIFT - 1)
    f = [0] * n
    f[0] = e[0]
    u2 = u1 = f[0] - two * m.m0
    if n > 1:
        f[1] = e[1]
        u1 = u2 + ((f[1] - f[0] + half) % two - half)
    for i in range(2, n):
        p = (a1 * u1 + a2 * u2 + rnd) >> sh
        fi = (p + e[i] + half) % two - half
        f[i] = fi
        u2, u1 = u1, u1 + ((fi - f[i - 1] + half) % two - half)
    return np.asarray(f, dtype=np.int64)


@dataclass
class CellResult:
    """Costs for one record at one fold ratio."""

    record: str
    ratio: float
    n: int
    itoh: bool
    max_dk: int
    folds: int
    fold_rate: float  # folds per 1000 samples
    bits_a: int
    bits_b: int
    bits_c: int
    payload_a: int
    payload_b: int
    payload_c: int
    h0_a: float
    h0_b: float
    h0_c: float
    lpc_sum_c: float  # (a1 + a2) / 2^14 of coder C
    big_ea: int  # count of |e_A| >= L for n >= 2
    roundtrip: bool
    no_fold: bool  # f == k

    @property
    def c_over_a(self) -> float:
        """C / A total bits."""
        return self.bits_c / self.bits_a

    @property
    def b_over_c(self) -> float:
        """B / C total bits."""
        return self.bits_b / self.bits_c

    @property
    def b_over_a(self) -> float:
        """B / A total bits."""
        return self.bits_b / self.bits_a


def eval_cell(
    record: str,
    x: np.ndarray,
    ratio: float,
    bits: int = 16,
    *,
    check_roundtrip: bool = True,
) -> CellResult:
    """Quantize, fold and cost one window at ``lambda = ratio * max|x|``."""
    x = np.asarray(x, dtype=float)
    peak = float(np.max(np.abs(x)))
    if not peak > 0:
        raise ValueError("signal is all zero")
    lam = ratio * peak
    half = 1 << (bits - 1)
    q = lam / half
    k = quantize(x, q)
    f = fold_codes(k, half)
    ea, _, _ = lpc2_residual(k)
    eb, _, _ = lpc2_residual(f)
    mc = encode_modular(f, half)
    pa, pb, pc = rice_cost_bits(ea), rice_cost_bits(eb), rice_cost_bits(mc.e)
    rt = bool(np.array_equal(decode_modular(mc), f)) if check_roundtrip else True
    nf = fold_count(k, f, half)
    return CellResult(
        record=record,
        ratio=ratio,
        n=int(x.size),
        itoh=itoh_holds(k, half),
        max_dk=int(np.max(np.abs(np.diff(k)))) if k.size > 1 else 0,
        folds=nf,
        fold_rate=1000.0 * nf / max(x.size - 1, 1),
        bits_a=HEADER_BITS_AB + pa,
        bits_b=HEADER_BITS_AB + pb,
        bits_c=HEADER_BITS_C + pc,
        payload_a=pa,
        payload_b=pb,
        payload_c=pc,
        h0_a=entropy_bits(ea),
        h0_b=entropy_bits(eb),
        h0_c=entropy_bits(mc.e),
        lpc_sum_c=(mc.a1 + mc.a2) / (1 << LPC_SHIFT),
        big_ea=int(np.count_nonzero(np.abs(ea[2:]) >= half)),
        roundtrip=rt,
        no_fold=bool(np.array_equal(f, k)),
    )


def tone_control(n: int = 120_000, seed: int = 20261129) -> np.ndarray:
    """Positive-control signal: 50 Hz sine at 48 kHz plus 1e-3 white noise."""
    t = np.arange(n) / 48_000.0
    rng = np.random.default_rng(seed)
    return np.sin(2 * np.pi * 50.0 * t) + 1e-3 * rng.standard_normal(n)
