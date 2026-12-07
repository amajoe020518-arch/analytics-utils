
import pytest
from stats import mean


def test_mean_basic():
    assert mean([10.0, 20.0, 30.0]) == 20.0


def test_mean_empty():
    with pytest.raises(ValueError):
        mean([])
