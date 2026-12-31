import numpy as np
import pytest

from modules.materi_04 import simulate_comparison


def test_comparison_shapes_and_reproducibility():
    first = simulate_comparison(100, 0.08, 10, 100, 0.20, 42)
    second = simulate_comparison(100, 0.08, 10, 100, 0.20, 42)
    assert len(first.time) == 101
    np.testing.assert_array_equal(first.stochastic_continuous, second.stochastic_continuous)


def test_comparison_deterministic_continuous_euler():
    result = simulate_comparison(100, 0.1, 1, 10, 0, 42)
    assert result.deterministic_continuous[-1] == pytest.approx(100 * (1.01 ** 10), rel=1e-6)


def test_discrete_compounding_is_distinct_from_euler_approximation():
    result = simulate_comparison(100, 0.1, 1, 2, 0, 42)
    assert result.deterministic_discrete[-1] == pytest.approx(110)
    assert result.deterministic_continuous[-1] == pytest.approx(110.25)


@pytest.mark.parametrize("initial,growth,duration,steps,volatility", [
    (0, 0.1, 10, 100, 0.2),
    (100, -0.1, 10, 100, 0.2),
    (100, float("nan"), 10, 100, 0.2),
    (100, 0.1, 0, 100, 0.2),
])
def test_comparison_validation(initial, growth, duration, steps, volatility):
    with pytest.raises(ValueError):
        simulate_comparison(initial, growth, duration, steps, volatility, 42)


def test_comparison_poisson_path_has_seeded_count_increments():
    result = simulate_comparison(10, 2, 1, 4, 0, 7)
    increments = np.diff(result.stochastic_discrete)
    assert np.all(increments >= 0)
    assert np.all(increments == increments.astype(int))
