import importlib
import os
import sys

# Programs are in codes/, tests are in test_cases/
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "codes"))

module = importlib.import_module("37_rotate_string")



def test_rotate_string_basic():
    assert module.rotate_string("abcdef", 2) == "efabcd"


def test_rotate_string_one():
    assert module.rotate_string("hello", 1) == "ohell"


def test_rotate_string_zero():
    assert module.rotate_string("hello", 0) == "hello"


def test_rotate_string_full_length():
    assert module.rotate_string("abc", 3) == "abc"


def test_rotate_string_empty():
    assert module.rotate_string("", 2) == ""
