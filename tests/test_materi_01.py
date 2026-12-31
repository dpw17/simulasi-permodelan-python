import numpy as np
import pytest

from modules.materi_01 import simulate_population


def test_population_growth_calculation():
    result = simulate_population(100, 0.10, 3)
    np.testing.assert_allclose(result.populations, [100, 110, 121, 133.1])


def test_population_growth_validation():
    with pytest.raises(ValueError):
        simulate_population(-1, 0.1, 3)


@pytest.mark.parametrize("initial,growth,periods", [
    (float("nan"), 0.1, 3),
    (100, float("inf"), 3),
    (100, 0.1, -1),
    (100, 0.1, 1.5),
])
def test_population_growth_rejects_invalid_values(initial, growth, periods):
    with pytest.raises(ValueError):
        simulate_population(initial, growth, periods)


def test_population_closed_form_matches_discrete_result():
    result = simulate_population(75, 0.08, 5)
    np.testing.assert_allclose(result.populations, [75 * (1.08 ** t) for t in range(6)])
