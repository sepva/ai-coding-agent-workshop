from shop.discounts import apply_discount
from shop.money import to_cents
from shop.names import display_name
from shop.shipping import shipping_cost
from shop.stock import in_stock


def test_to_cents_rounds_correctly():
    assert to_cents(19.99) == 1999


def test_discount_takes_percent_as_whole_number():
    assert apply_discount(100, 20) == 80


def test_one_item_left_is_in_stock():
    assert in_stock({"apple": 1}, "apple")


def test_display_name_first_then_last():
    assert display_name("Ada", "Lovelace") == "Ada Lovelace"


def test_free_shipping_from_exactly_50():
    assert shipping_cost(50) == 0
