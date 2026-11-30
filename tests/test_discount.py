import pytest
from discount import calculate_price


@pytest.mark.parametrize("price, discount, expected", [
    (100, 10, 90),
    (200, 25, 150),
    (100, 0, 100),
    (100, 100, 0),
    (100, 50, 50),
])
def test_calculate_price(price, discount, expected):
    assert calculate_price(price, discount) == expected
