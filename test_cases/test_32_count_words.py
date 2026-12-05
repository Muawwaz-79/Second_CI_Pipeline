import importlib
import os
import sys

# Programs are in codes/, tests are in test_cases/
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "codes"))

module = importlib.import_module("32_count_words")



def test_count_words_normal():
    assert module.count_words("Hello world") == 2


def test_count_words_sentence():
    assert module.count_words("The quick brown fox") == 4


def test_count_words_single():
    assert module.count_words("Hello") == 1


def test_count_words_empty():
    assert module.count_words("") == 0


def test_count_words_extra_spaces():
    assert module.count_words("  Hello   world  ") == 2
