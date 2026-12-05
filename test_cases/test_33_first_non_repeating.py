import importlib
import os
import sys

# Programs are in codes/, tests are in test_cases/
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "codes"))

module = importlib.import_module("33_first_non_repeating")



def test_first_non_repeating_swiss():
    assert module.first_non_repeating("swiss") == "w"


def test_first_non_repeating_aabbc():
    assert module.first_non_repeating("aabbc") == "c"


def test_first_non_repeating_all_repeat():
    assert module.first_non_repeating("aabb") is None


def test_first_non_repeating_first_char():
    assert module.first_non_repeating("abcab") == "c"


def test_first_non_repeating_empty():
    assert module.first_non_repeating("") is None
