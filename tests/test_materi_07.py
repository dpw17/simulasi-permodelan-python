import math
import numpy as np
import pytest

from modules.materi_07 import estimate_pi


def test_monte_carlo_pi_reproducibility_and_error():
    first = estimate_pi(100000, 42)
    second = estimate_pi(100000, 42)
    np.testing.assert_array_equal(first.x, second.x)
    assert first.inside_count == int(first.inside.sum())
    assert first.outside_count == 100000 - first.inside_count
    assert abs(first.estimate - math.pi) < 0.02
    assert first.convergence_estimates[-1] == first.estimate


@pytest.mark.parametrize("count,seed", [(0, 42), (-1, 42), (100.5, 42)])
def test_monte_carlo_validation(count, seed):
    with pytest.raises(ValueError):
        estimate_pi(count, seed)
