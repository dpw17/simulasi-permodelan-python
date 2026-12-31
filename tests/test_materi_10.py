import numpy as np
import pytest

from modules.materi_10 import simulate_reorder_inventory


def test_reorder_inventory_reproducibility_and_conservation():
    first = simulate_reorder_inventory(100, 30, 100, 8, 3, 365, 42)
    second = simulate_reorder_inventory(100, 30, 100, 8, 3, 365, 42)
    np.testing.assert_array_equal(first.demand, second.demand)
    assert np.all(first.stock >= 0)
    assert np.all(first.unmet >= 0)
    assert first.order_count >= 0


def test_reorder_inventory_no_stock_double_count():
    result = simulate_reorder_inventory(100, 30, 100, 0, 3, 30, 42)
    np.testing.assert_array_equal(result.incoming, np.zeros(30))
    np.testing.assert_array_equal(result.demand, np.zeros(30))
    assert result.order_count == 0


def test_reorder_arrival_occurs_after_configured_lead_time():
    result = simulate_reorder_inventory(0, 0, 10, 0, 2, 4, 42)
    np.testing.assert_array_equal(result.order_quantity, [10, 0, 0, 0])
    np.testing.assert_array_equal(result.incoming, [0, 0, 10, 0])
    assert result.order_count == 1


@pytest.mark.parametrize("initial,s,reorder,mean,lead,days", [
    (-1, 30, 100, 8, 3, 100),
    (100, -1, 100, 8, 3, 100),
    (100, 30, 20, 8, 3, 100),
    (100, 30, 100, -1, 3, 100),
    (100, 30, 100, 8, 0, 100),
])
def test_reorder_inventory_validation(initial, s, reorder, mean, lead, days):
    with pytest.raises(ValueError):
        simulate_reorder_inventory(initial, s, reorder, mean, lead, days, 42)
