import numpy as np
import pytest

from modules.materi_02 import simulate_service


def test_service_schedule():
    result = simulate_service(3, 2, 3)
    np.testing.assert_allclose(result.start_times, [0, 3, 6])
    np.testing.assert_allclose(result.finish_times, [3, 6, 9])
    assert result.completed_customers == 3


def test_service_queue_wait_when_arrival_overlap():
    result = simulate_service(4, 1, 3)
    np.testing.assert_allclose(result.start_times, [0, 3, 6, 9])


def test_service_schedule_when_arrivals_keep_server_idle():
    result = simulate_service(3, 5, 2)
    np.testing.assert_allclose(result.start_times, [0, 5, 10])
    np.testing.assert_allclose(result.finish_times, [2, 7, 12])


def test_service_rejects_overflowing_schedule():
    with pytest.raises(ValueError):
        simulate_service(2, 0, 1e308)


@pytest.mark.parametrize("count,arrival,service", [
    (0, 2, 3),
    (-1, 2, 3),
    (1.5, 2, 3),
    (3, float("nan"), 3),
    (3, 2, float("inf")),
])
def test_service_rejects_invalid_values(count, arrival, service):
    with pytest.raises(ValueError):
        simulate_service(count, arrival, service)
