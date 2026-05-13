import sys
import os

sys.path.append(os.path.abspath("src"))

from game import check_guess, is_valid_guess


def test_guess_too_low():
    assert check_guess(5, 10) == "too low"


def test_guess_too_high():
    assert check_guess(15, 10) == "too high"


def test_guess_correct():
    assert check_guess(10, 10) == "correct"


def test_valid_guess():
    assert is_valid_guess("25") is True


def test_invalid_guess():
    assert is_valid_guess("hello") is False