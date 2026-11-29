"""Synthetic checks for the FS-2 coders (prereg-2026-11-29-fs2.md)."""

from __future__ import annotations

import numpy as np
import pytest

from foldcrypt import fs2

L = 1 << 15


def test_wrap_range_and_congruence() -> None:
    v = np.arange(-5 * L, 5 * L, 997, dtype=np.int64)
    w = fs2.wrap(v, L)
    assert w.min() >= -L and w.max() < L
    assert np.all((v - w) % (2 * L) == 0)
    with pytest.raises(ValueError):
        fs2.wrap(v, 0)


@pytest.mark.parametrize("seed", [1, 2, 3])
def test_rice_writer_matches_cost_and_decodes(seed: int) -> None:
    rng = np.random.default_rng(seed)
    e = rng.laplace(0, 40, size=1000).astype(np.int64)
    e[rng.integers(0, 1000, size=3)] = 70_000  # force escape blocks
    bits = fs2.rice_encode(e)
    assert len(bits) == fs2.rice_cost_bits(e)
    np.testing.assert_array_equal(fs2.rice_decode(bits, e.size), e)


def test_rice_zero_block_and_short_tail() -> None:
    e = np.zeros(300, dtype=np.int64)
    # two blocks (256 + 44); an all-zero block escapes with width 0 (5 + 5 bits)
    assert fs2.rice_cost_bits(e) == 2 * (5 + 5)
    np.testing.assert_array_equal(fs2.rice_decode(fs2.rice_encode(e), 300), e)


@pytest.mark.parametrize("seed", [11, 12])
def test_modular_roundtrip_with_itoh_violations(seed: int) -> None:
    rng = np.random.default_rng(seed)
    k = np.cumsum(rng.integers(-3 * L // 2, 3 * L // 2, size=4000)).astype(np.int64)
    f = fs2.fold_codes(k, L)
    assert not fs2.itoh_holds(k, L)
    m = fs2.encode_modular(f, L)
    assert m.e.min() >= -L
    np.testing.assert_array_equal(fs2.decode_modular(m), f)


def test_modular_equals_original_when_itoh_holds() -> None:
    x = fs2.tone_control(20_000, 7)
    q = 0.25 / L
    k = fs2.quantize(x, q)
    f = fs2.fold_codes(k, L)
    assert fs2.itoh_holds(k, L) and fs2.fold_count(k, f, L) > 0
    m = fs2.encode_modular(f, L)
    ea, _, _ = fs2.lpc2_residual(k)
    np.testing.assert_array_equal(m.e[2:], ea[2:])


def test_negative_control_no_fold_identical_payloads() -> None:
    c = fs2.eval_cell("tone", fs2.tone_control(20_000, 5), 1.25)
    assert c.no_fold and c.folds == 0
    assert c.payload_a == c.payload_b == c.payload_c
    assert c.bits_c - c.bits_a == fs2.HEADER_BITS_C - fs2.HEADER_BITS_AB


def test_positive_control_c_matches_a_and_b_pays_for_folds() -> None:
    c = fs2.eval_cell("tone", fs2.tone_control(20_000, 20261129), 0.25)
    assert c.itoh and c.roundtrip and c.fold_rate > 1
    assert abs(c.c_over_a - 1) <= 0.005
    assert c.b_over_c > 1.1


def test_folded_codes_rejected_out_of_range() -> None:
    with pytest.raises(ValueError):
        fs2.encode_modular(np.array([0, L], dtype=np.int64), L)


def test_entropy_bits_uniform() -> None:
    assert fs2.entropy_bits(np.array([0, 1, 2, 3] * 8)) == pytest.approx(64.0)
