import importlib
import os
import sys

# Programs are in codes/, tests are in test_cases/
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "codes"))

module = importlib.import_module("35_move_zeros")



def test_move_zeros_basic():
    assert module.move_zeros([0, 1, 0, 3, 12]) == [1, 3, 12, 0, 0]


def test_move_zeros_no_zero():
    assert module.move_zeros([1, 2, 3]) == [1, 2, 3]


def test_move_zeros_all_zero():
    assert module.move_zeros([0, 0, 0]) == [0, 0, 0]


def test_move_zeros_empty():
    assert module.move_zeros([]) == []


def test_move_zeros_order():
    assert module.move_zeros([0, 0, 1]) == [1, 0, 0]
