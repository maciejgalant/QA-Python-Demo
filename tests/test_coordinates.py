import pytest
from coordinates import is_valid_latitude


@pytest.mark.parametrize("lat", [-90, 0, 52.23, 90])
def test_valid_latitude(lat):
    assert is_valid_latitude(lat)


@pytest.mark.parametrize("lat", [-90.01, 90.01])
def test_invalid_latitude(lat):
    assert not is_valid_latitude(lat)
