import numpy as np
import pytest

from modules.materi_09 import simulate_mm_c, erlang_c


def test_mm_c_reproducibility_and_wait_equation():
    first = simulate_mm_c(500, 0.8, 1.0, 1, 42)
    second = simulate_mm_c(500, 0.8, 1.0, 1, 42)
    np.testing.assert_array_equal(first.arrival_times, second.arrival_times)
    assert first.stable
    assert np.all(first.waits >= 0)
    assert first.served_count == 500


def test_mm_c_rejects_unstable_as_theoretical_values():
    result = simulate_mm_c(100, 2.0, 1.0, 1, 42)
    assert not result.stable
    assert np.isinf(result.theoretical_wait)


def test_erlang_c_mmc1_values():
    wq, w, lq, l, utilization = erlang_c(0.5, 1.0, 1)
    assert wq == pytest.approx(1.0)
    assert w == pytest.approx(2.0)
    assert lq == pytest.approx(0.5)
    assert l == pytest.approx(1.0)
    assert utilization == pytest.approx(0.5)


def test_erlang_c_two_server_values():
    wq, w, lq, l, utilization = erlang_c(1.5, 1.0, 2)
    assert wq == pytest.approx(9 / 7)
    assert w == pytest.approx(16 / 7)
    assert lq == pytest.approx(27 / 14)
    assert l == pytest.approx(24 / 7)
    assert utilization == pytest.approx(0.75)
