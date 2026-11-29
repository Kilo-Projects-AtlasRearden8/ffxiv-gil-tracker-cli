"""Tests for giltrack_math money math."""

import pytest

from giltrack_math import add, flip_roi, flip_profit, format_gil, net_gil, parse_gil, subtract


def test_add():
    assert add([100, 200, 300]) == 600
    assert add([5]) == 5
    assert add([]) == 0


def test_subtract():
    assert subtract([1000, 200, 300]) == 500
    assert subtract([42]) == 42
    assert subtract([]) == 0


def test_net_gil():
    assert net_gil(1000, 400) == 600
    assert net_gil(400, 1000) == -600


def test_flip_profit():
    assert flip_profit(100, 150) == 50
    assert flip_profit(100, 150, 10) == 500
    assert flip_profit(200, 150) == -50


def test_flip_roi():
    assert flip_roi(100, 150) == 50.0
    assert flip_roi(100, 150, 10) == 50.0
    assert flip_roi(100, 80) == -20.0
    assert flip_roi(0, 100) is None


def test_format_gil():
    assert format_gil(1000) == "1,000g"
    assert format_gil(5) == "5g"
    assert format_gil(1234567) == "1,234,567g"


def test_parse_gil():
    assert parse_gil("1000") == 1000
    assert parse_gil("1,000") == 1000
    assert parse_gil("50,000g") == 50000
    assert parse_gil("50000G") == 50000

    with pytest.raises(ValueError):
        parse_gil("")
