import numpy as np
import pytest

from modules.materi_08 import simulate_des


def test_des_event_order_and_reproducibility():
    first = simulate_des(20, 2.0, 1.5, 42)
    second = simulate_des(20, 2.0, 1.5, 42)
    np.testing.assert_array_equal(first.arrival_times, second.arrival_times)
    assert len(first.event_log) == 40
    assert np.all(first.start_times >= first.arrival_times)
    assert np.all(first.finish_times >= first.start_times)
    assert np.all(first.waits >= 0)


@pytest.mark.parametrize("count,interarrival,service,seed", [
    (0, 2, 1.5, 42),
    (10, 0, 1.5, 42),
    (10, 2, 0, 42),
])
def test_des_validation(count, interarrival, service, seed):
    with pytest.raises(ValueError):
        simulate_des(count, interarrival, service, seed)
