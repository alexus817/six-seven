"""Tests for six_seven package."""

import io
import sys

from six_seven import get_six_seven, print_six_seven


def test_get_six_seven():
    """Test that get_six_seven returns 67."""
    assert get_six_seven() == 67


def test_print_six_seven(capsys):
    """Test that print_six_seven prints 67."""
    print_six_seven()
    captured = capsys.readouterr()
    assert captured.out.strip() == "67"
