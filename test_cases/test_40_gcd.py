import importlib
import os
import sys

# Programs are in codes/, tests are in test_cases/
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "codes"))

module = importlib.import_module("40_gcd")



def test_gcd_basic():
    assert module.gcd(12, 18) == 6


def test_gcd_coprime():
    assert module.gcd(7, 13) == 1


def test_gcd_same():
    assert module.gcd(10, 10) == 10


def test_gcd_one_zero():
    assert module.gcd(0, 5) == 5


def test_gcd_large():
    assert module.gcd(48, 36) == 12
