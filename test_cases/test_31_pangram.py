import importlib
import os
import sys

# Programs are in codes/, tests are in test_cases/
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "codes"))

module = importlib.import_module("31_pangram")



def test_pangram_true():
    assert module.is_pangram("The quick brown fox jumps over the lazy dog") is True


def test_pangram_false():
    assert module.is_pangram("Hello World") is False


def test_pangram_uppercase():
    assert module.is_pangram("THE QUICK BROWN FOX JUMPS OVER THE LAZY DOG") is True


def test_pangram_missing_letter():
    # Missing 'z' and a few other letters
    assert module.is_pangram("The quick brown fox jumps over the lazy do") is False


def test_pangram_empty():
    assert module.is_pangram("") is False
