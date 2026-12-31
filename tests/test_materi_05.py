import numpy as np
import pytest

from modules.materi_05 import sample_distribution


def test_normal_distribution_statistics():
    result = sample_distribution("normal", 50000, 10, 2, 42)
    assert abs(result.empirical_mean - 10) < 0.1
    assert abs(result.empirical_variance - 4) < 0.15


def test_distribution_reproducibility():
    first = sample_distribution("poisson", 1000, 3, 0, 42)
    second = sample_distribution("poisson", 1000, 3, 0, 42)
    np.testing.assert_array_equal(first.samples, second.samples)


@pytest.mark.parametrize("name,count,p1,p2", [
    ("uniform", 100, 5, 5),
    ("normal", 100, 0, -1),
    ("binomial", 100, 10, 1.2),
    ("poisson", 100, -1, 0),
    ("exponential", 100, 0, 0),
])
def test_distribution_validation(name, count, p1, p2):
    with pytest.raises(ValueError):
        sample_distribution(name, count, p1, p2, 42)
