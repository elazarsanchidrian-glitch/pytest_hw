import pytest
from user_manager import UserManager


@pytest.fixture
def user_manager():
    """Creates a fresh instance of a UserManager before each test"""
    return UserManager()


def test_add_user(user_manager):
    user_manager.add_user("john", "john@example.com")

    assert user_manager.get_user("john") == "john@example.com"


def test_add_duplicate_user(user_manager):
    user_manager.add_user("john", "john@example.com")

    with pytest.raises(ValueError):
        user_manager.add_user("john", "john@example.com")