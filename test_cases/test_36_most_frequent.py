import importlib
import os
import sys

# Programs are in codes/, tests are in test_cases/
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "codes"))

module = importlib.import_module("36_most_frequent")



def test_most_frequent_numbers():
    assert module.most_frequent([1, 2, 2, 3, 2, 4]) == 2


def test_most_frequent_strings():
    assert module.most_frequent(["a", "b", "a", "c", "a"]) == "a"


def test_most_frequent_single():
    assert module.most_frequent([7]) == 7


def test_most_frequent_empty():
    assert module.most_frequent([]) is None
