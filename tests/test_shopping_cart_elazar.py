import pytest
from shopping_cart import ShoppingCart


@pytest.fixture
def cart():
    return ShoppingCart()


def test_add_new_item(cart):
    cart.add_item("Apple", 3)

    assert cart.get_quantity("Apple") == 3


def test_add_existing_item(cart):
    cart.add_item("Apple", 2)
    cart.add_item("Apple", 3)

    assert cart.get_quantity("Apple") == 5


def test_add_invalid_quantity(cart):
    with pytest.raises(ValueError):
        cart.add_item("Apple", 0)


def test_add_negative_quantity(cart):
    with pytest.raises(ValueError):
        cart.add_item("Apple", -2)


def test_remove_item(cart):
    cart.add_item("Apple", 3)

    cart.remove_item("Apple")

    assert cart.get_quantity("Apple") == 0


def test_remove_missing_item(cart):
    with pytest.raises(ValueError):
        cart.remove_item("Apple")


def test_get_existing_item(cart):
    cart.add_item("Milk", 4)

    result = cart.get_quantity("Milk")

    assert result == 4


def test_get_missing_item(cart):
    result = cart.get_quantity("Bread")

    assert result == 0


def test_total_items_empty(cart):
    assert cart.total_items() == 0


def test_total_items_multiple_products(cart):
    cart.add_item("Apple", 2)
    cart.add_item("Banana", 3)
    cart.add_item("Orange", 5)

    assert cart.total_items() == 10