"""FS-2: pre-registered storage cost of the fold domain (2026-11-29).

Prereg: artifacts/folding-scout/prereg-2026-11-29-fs2.md (committed before any
measured-data number). CPU only. Reads the checksum-pinned CWRU and Paderborn
caches; never downloads.

    python scripts/fs2_fold_storage.py | tee artifacts/folding-scout/fs2-2026-11-29.log
"""

from __future__ import annotations

import platform
import statistics
import sys
import time

import numpy as np

from foldcrypt import fs2
from foldcrypt import paderborn as pb
from foldcrypt import realdata as rd

N = 120_000
BITS = 16
RATIOS = rd.RATIOS
NEG_RATIO = 1.25
H1_BAR = 1.02
H2_BAR = 1.10
H2_RATE = 1.0
H3_BAR = 1.05
POS_TOL = 0.005


def records() -> list[tuple[str, np.ndarray]]:
    """The 13 pinned CWRU and 12 Paderborn windows (first N samples)."""
    out = []
    for fid, (sr, _label, _sha) in rd.CWRU_FILES.items():
        x = rd.load_de(rd.fetch(fid, None, download=False))
        out.append((f"CWRU {fid}@{sr // 1000}k", x[:N]))
    for b in pb.BEARINGS:
        for cond in pb.CONDITIONS:
            x = pb.load_vibration(pb.fetch(b, cond, None, download=False))
            out.append((f"PU {b}/{cond}", x[:N]))
    return out


def row(c: fs2.CellResult) -> str:
    """One log line per cell."""
    return (
        f"{c.record:24s} r={c.ratio:<4} itoh={'Y' if c.itoh else 'N'} "
        f"maxdk={c.max_dk:7d} folds={c.folds:6d} rate={c.fold_rate:8.3f} | "
        f"A {c.bits_a / c.n:7.4f} B {c.bits_b / c.n:7.4f} C {c.bits_c / c.n:7.4f} b/s | "
        f"C/A {c.c_over_a:.4f} B/C {c.b_over_c:.4f} | "
        f"H0 A {c.h0_a / c.n:7.4f} B {c.h0_b / c.n:7.4f} C {c.h0_c / c.n:7.4f} | "
        f"sumC {c.lpc_sum_c:.5f} |eA|>=L {c.big_ea} rt={'OK' if c.roundtrip else 'FAIL'}"
    )


def main() -> int:
    """Run controls and the 150 measured cells; print verdicts."""
    t0, c0 = time.time(), time.process_time()
    print("# FS-2 storage cost of the fold domain, prereg-2026-11-29-fs2.md")
    print(
        f"# {time.strftime('%Y-%m-%d %H:%M %Z')}; Python {platform.python_version()}; "
        f"numpy {np.__version__}"
    )
    print(
        f"# N={N} B={BITS} L={1 << (BITS - 1)} ratios={RATIOS} neg={NEG_RATIO} "
        f"block={fs2.RICE_BLOCK} header A/B={fs2.HEADER_BITS_AB} C={fs2.HEADER_BITS_C} bits"
    )
    print(
        "# cost = (header + block-adaptive Rice/escape payload) / N, bits/sample; "
        "H0 = zero-order entropy, no header (secondary)"
    )
    invalid: list[str] = []

    print("\n## Positive control (50 Hz tone + 1e-3 noise, seed 20261129, r=0.25)")
    tone = fs2.tone_control(N, 20261129)
    pc = fs2.eval_cell("tone", tone, 0.25, BITS)
    print(row(pc))
    pos_ok = abs(pc.c_over_a - 1.0) <= POS_TOL and pc.roundtrip
    print(
        f"positive control |C/A-1| = {abs(pc.c_over_a - 1):.5f} (bar {POS_TOL}): "
        f"{'PASS' if pos_ok else 'FAIL'}"
    )
    if not pos_ok:
        invalid.append("positive control")

    recs = records()
    print(
        f"\n## Negative control (r={NEG_RATIO}, no folding) on tone + {len(recs)} records"
    )
    neg_fail = 0
    for name, x in [("tone", tone), *recs]:
        c = fs2.eval_cell(name, x, NEG_RATIO, BITS)
        # Amendment B: C must equal A only where the Itoh condition holds; without
        # side information C cannot tell a fast slew (|dk| >= L) from a fold.
        c_ok = c.payload_c == c.payload_a if c.itoh else True
        ok = c.no_fold and c.payload_a == c.payload_b and c_ok and c.roundtrip
        neg_fail += not ok
        print(
            f"{name:24s} f==k {c.no_fold} itoh={'Y' if c.itoh else 'N'} maxdk={c.max_dk:7d} "
            f"payload A {c.payload_a} B {c.payload_b} C {c.payload_c} C/A {c.c_over_a:.4f} "
            f"rt={'OK' if c.roundtrip else 'FAIL'} {'PASS' if ok else 'FAIL'}"
        )
    print(f"negative control: {len(recs) + 1 - neg_fail}/{len(recs) + 1} PASS")
    if neg_fail:
        invalid.append("negative control")

    print(f"\n## Measured cells ({len(recs)} records x {len(RATIOS)} ratios)")
    cells: list[fs2.CellResult] = []
    for name, x in recs:
        for r in RATIOS:
            c = fs2.eval_cell(name, x, r, BITS)
            cells.append(c)
            print(row(c))
    rt_fail = sum(not c.roundtrip for c in cells) + (not pc.roundtrip)
    print(
        f"\nround-trip (decode C == folded stream, bit-exact): "
        f"{len(cells) + 1 - rt_fail}/{len(cells) + 1} cells incl. positive control "
        f"(+ {len(recs) + 1} negative-control cells above)"
    )
    if rt_fail:
        invalid.append("round-trip")

    print("\n## Verdicts")
    if invalid:
        print(f"RUN INVALID: control failure(s): {', '.join(invalid)}")
    it = [c for c in cells if c.itoh]
    if it:
        worst = max(it, key=lambda c: c.c_over_a)
        h1 = "HELD" if worst.c_over_a <= H1_BAR else "FALSIFIED"
        print(
            f"H1 (Itoh cells, C <= {H1_BAR}*A on every cell): {len(it)} cells; "
            f"C/A min {min(c.c_over_a for c in it):.4f} median "
            f"{statistics.median(c.c_over_a for c in it):.4f} max {worst.c_over_a:.4f} "
            f"({worst.record} r={worst.ratio}) -> {h1}"
        )
    else:
        print("H1: no Itoh-holding cell -> UNTESTABLE")
    q2 = [c for c in cells if c.fold_rate >= H2_RATE]
    if q2:
        worst = min(q2, key=lambda c: c.b_over_c)
        h2 = "HELD" if worst.b_over_c >= H2_BAR else "FALSIFIED"
        below = sum(c.b_over_c < H2_BAR for c in q2)
        print(
            f"H2 (fold rate >= {H2_RATE}/1000, B >= {H2_BAR}*C on every cell): {len(q2)} cells; "
            f"B/C min {worst.b_over_c:.4f} ({worst.record} r={worst.ratio}) median "
            f"{statistics.median(c.b_over_c for c in q2):.4f} max "
            f"{max(c.b_over_c for c in q2):.4f}; below bar {below} -> {h2}"
        )
    else:
        print("H2: no qualifying cell -> UNTESTABLE")
    v3 = [c for c in cells if not c.itoh]
    if v3:
        med = statistics.median(c.c_over_a for c in v3)
        h3 = "HELD" if med <= H3_BAR else "FALSIFIED"
        print(
            f"H3 (exploratory, Itoh-violating cells, median C/A <= {H3_BAR}): {len(v3)} cells; "
            f"C/A min {min(c.c_over_a for c in v3):.4f} median {med:.4f} max "
            f"{max(c.c_over_a for c in v3):.4f}; cells with C/A > {H1_BAR}: "
            f"{sum(c.c_over_a > H1_BAR for c in v3)}; cells with any |e_A|>=L: "
            f"{sum(c.big_ea > 0 for c in v3)}; C LPC sum range "
            f"{min(c.lpc_sum_c for c in v3):.5f}..{max(c.lpc_sum_c for c in v3):.5f} -> {h3}"
        )
    else:
        print("H3: no Itoh-violating cell -> UNTESTABLE")

    print("\n## Context (no verdict)")
    print(
        f"all cells: C/A median {statistics.median(c.c_over_a for c in cells):.4f}, "
        f"B/A median {statistics.median(c.b_over_a for c in cells):.4f}, "
        f"A bits/sample {min(c.bits_a / c.n for c in cells):.3f}.."
        f"{max(c.bits_a / c.n for c in cells):.3f} vs 16-bit folded word"
    )
    for r in RATIOS:
        rc = [c for c in cells if c.ratio == r]
        print(
            f"r={r:<4}: itoh {sum(c.itoh for c in rc):2d}/{len(rc)}, median C/A "
            f"{statistics.median(c.c_over_a for c in rc):.4f}, median B/C "
            f"{statistics.median(c.b_over_c for c in rc):.4f}, median fold rate "
            f"{statistics.median(c.fold_rate for c in rc):.3f}/1000"
        )
    print(
        "\n## Context by data set (post hoc, added after the first look at results; no verdict)"
    )
    groups = {
        "CWRU 48 kHz": [
            c for c in cells if c.record.startswith("CWRU") and "@48k" in c.record
        ],
        "CWRU 12 kHz": [
            c for c in cells if c.record.startswith("CWRU") and "@12k" in c.record
        ],
        "Paderborn 64 kHz": [c for c in cells if c.record.startswith("PU")],
    }
    for g, gc in groups.items():
        q = [c for c in gc if c.fold_rate >= H2_RATE]
        v = [c for c in gc if not c.itoh]
        print(
            f"{g:17s}: {len(gc)} cells, itoh {sum(c.itoh for c in gc)}; median b/s "
            f"A {statistics.median(c.bits_a / c.n for c in gc):.3f} "
            f"B {statistics.median(c.bits_b / c.n for c in gc):.3f} "
            f"C {statistics.median(c.bits_c / c.n for c in gc):.3f}; "
            f"median C/A {statistics.median(c.c_over_a for c in gc):.4f} "
            f"(Itoh-violating {statistics.median(c.c_over_a for c in v) if v else float('nan'):.4f}, "
            f"max {max(c.c_over_a for c in gc):.4f}); median B/C "
            f"{statistics.median(c.b_over_c for c in gc):.4f}; H2-qualifying cells with "
            f"B/C >= {H2_BAR}: {sum(c.b_over_c >= H2_BAR for c in q)}/{len(q)}"
        )
    print(f"\n# wall {time.time() - t0:.1f} s, CPU {time.process_time() - c0:.1f} s")
    return 1 if invalid else 0


if __name__ == "__main__":
    sys.exit(main())
