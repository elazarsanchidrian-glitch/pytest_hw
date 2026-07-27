import os
import pytest
from file_manager import FileManager


@pytest.fixture
def file_manager():
    manager = FileManager()

    yield manager

    if os.path.exists("test_file.txt"):
        os.remove("test_file.txt")



# PASSING TESTS


def test_create_file(file_manager):
    file_manager.create_file("test_file.txt", "Hello")

    assert os.path.exists("test_file.txt")


def test_read_file(file_manager):
    file_manager.create_file("test_file.txt", "Hello")

    result = file_manager.read_file("test_file.txt")

    assert result == "Hello"


def test_append_to_existing_file(file_manager):
    file_manager.create_file("test_file.txt", "Hello")

    file_manager.append_file("test_file.txt", " World")

    result = file_manager.read_file("test_file.txt")

    assert result == "Hello World"


def test_count_one_line(file_manager):
    file_manager.create_file("test_file.txt", "Hello")

    result = file_manager.count_lines("test_file.txt")

    assert result == 1


def test_is_file_empty(file_manager):
    file_manager.create_file("test_file.txt", "")

    result = file_manager.is_file_empty("test_file.txt")

    assert result is True



# FAILING TESTS


def test_fail_wrong_content(file_manager):
    file_manager.create_file("test_file.txt", "Hello")

    result = file_manager.read_file("test_file.txt")

    assert result == "Goodbye"


def test_fail_wrong_line_count(file_manager):
    file_manager.create_file("test_file.txt", "One\nTwo")

    result = file_manager.count_lines("test_file.txt")

    assert result == 5


def test_fail_file_empty(file_manager):
    file_manager.create_file("test_file.txt", "Python")

    result = file_manager.is_file_empty("test_file.txt")

    assert result is True


def test_fail_file_exists():
    assert os.path.exists("test_file.txt")


def test_fail_false_assertion():
   assert False