import numpy as np
import pytest

from modules.materi_06 import generate_random_numbers


def test_lcg_reproducibility_and_range():
    first = generate_random_numbers(42, 1664525, 1013904223, 4294967296, 100)
    second = generate_random_numbers(42, 1664525, 1013904223, 4294967296, 100)
    np.testing.assert_array_equal(first.lcg_uniform, second.lcg_uniform)
    assert first.lcg_uniform.min() >= 0
    assert first.lcg_uniform.max() < 1
    assert np.all(first.python_values >= 0)
    assert np.all(first.python_values < 1)
    np.testing.assert_array_equal(first.python_values, first.python_uniform)


@pytest.mark.parametrize("seed,a,c,m,count", [
    (-1, 5, 3, 16, 10),
    (16, 5, 3, 16, 10),
    (1, -5, 3, 16, 10),
    (1, 5, 3, 0, 10),
    (1, 5, 3, 2**64, 10),
])
def test_lcg_validation(seed, a, c, m, count):
    with pytest.raises(ValueError):
        generate_random_numbers(seed, a, c, m, count)
