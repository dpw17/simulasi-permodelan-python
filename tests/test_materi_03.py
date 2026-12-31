import numpy as np
import pytest

from modules.materi_03 import simulate_inventory


def test_inventory_calculation():
    result = simulate_inventory(100, 30, 25, 12)
    assert result.final_stock == 160
    assert result.total_incoming == 360
    assert result.total_demand == 300


def test_inventory_never_negative():
    result = simulate_inventory(10, 0, 25, 3)
    np.testing.assert_array_equal(result.stock, [0, 0, 0])
    np.testing.assert_array_equal(result.unmet_demand, [15, 25, 25])


def test_inventory_conservation_after_unmet_demand():
    result = simulate_inventory(10, 5, 8, 4)
    fulfilled = result.total_demand - result.unmet_demand.sum()
    assert result.final_stock == 10 + 20 - fulfilled


def test_inventory_rejects_overflowing_available_stock():
    with pytest.raises(ValueError):
        simulate_inventory(1e308, 1e308, 0, 2)


@pytest.mark.parametrize("initial,incoming,demand,periods", [
    (-1, 5, 8, 4),
    (10, -5, 8, 4),
    (10, 5, -8, 4),
    (float("nan"), 5, 8, 4),
    (10, 5, float("inf"), 4),
    (10, 5, 8, 0),
    (10, 5, 8, 2.5),
])
def test_inventory_rejects_invalid_values(initial, incoming, demand, periods):
    with pytest.raises(ValueError):
        simulate_inventory(initial, incoming, demand, periods)
