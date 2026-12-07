import pytest
from stats import mean, median


def test_mean_basic():
    assert mean([10.0, 20.0, 30.0]) == 20.0


def test_mean_empty():
    with pytest.raises(ValueError):
        mean([])


def test_median_odd():
    assert median([30.0, 10.0, 20.0]) == 99.0
