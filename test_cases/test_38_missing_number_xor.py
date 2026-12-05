import importlib
import os
import sys

# Programs are in codes/, tests are in test_cases/
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "codes"))

module = importlib.import_module("38_missing_number_xor")



def test_missing_number_middle():
    assert module.missing_number_xor([1, 2, 4, 5]) == 3


def test_missing_number_first():
    assert module.missing_number_xor([2, 3, 4]) == 1


def test_missing_number_last():
    assert module.missing_number_xor([1, 2, 3]) == 4


def test_missing_number_single_missing():
    assert module.missing_number_xor([1]) == 2
