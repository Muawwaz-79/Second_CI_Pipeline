import importlib
import os
import sys

# Programs are in codes/, tests are in test_cases/
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "codes"))

module = importlib.import_module("39_transpose_matrix")



def test_transpose_matrix_2x3():
    assert module.transpose_matrix([[1, 2, 3], [4, 5, 6]]) == [[1, 4], [2, 5], [3, 6]]


def test_transpose_matrix_square():
    assert module.transpose_matrix([[1, 2], [3, 4]]) == [[1, 3], [2, 4]]


def test_transpose_matrix_single_row():
    assert module.transpose_matrix([[1, 2, 3]]) == [[1], [2], [3]]


def test_transpose_matrix_empty():
    assert module.transpose_matrix([]) == []
