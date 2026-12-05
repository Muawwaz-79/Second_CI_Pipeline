import importlib
import os
import sys

# Programs are in codes/, tests are in test_cases/
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "codes"))

module = importlib.import_module("34_check_sorted")



def test_sorted_list():
    assert module.is_sorted([1, 2, 3, 4, 5]) is True


def test_unsorted_list():
    assert module.is_sorted([1, 3, 2, 4]) is False


def test_empty_list():
    assert module.is_sorted([]) is True


def test_single_element():
    assert module.is_sorted([5]) is True


def test_equal_elements():
    assert module.is_sorted([2, 2, 2]) is True
