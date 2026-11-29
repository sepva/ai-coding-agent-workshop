from cart import cart_total
from invoice import invoice_total
from pricing import compute_total


def test_compute_total():
    assert compute_total([10, 10], 0.5) == 30


def test_callers():
    assert cart_total([100]) == 106
    assert invoice_total([{"price": 100}]) == 121
