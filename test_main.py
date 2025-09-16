import pytest
from main import process_stock


def test_total_value_correct():
    products = [("p1", 100.0, 2), ("p2", 50.0, 4)]
    value, _ = process_stock(products)
    assert value == 100*2 + 50*4


def test_out_of_stock_identification():
    products = [("p1", 100.0, 0), ("p2", 50.0, 3)]
    _, out = process_stock(products)
    assert "p1" in out and "p2" not in out


def test_string_price_conversion():
    products = [("p1", "99.99", 2)]
    value, _ = process_stock(products)
    assert value == pytest.approx(199.98, 0.01)


def test_negative_stock_treated_as_zero():
    products = [("p1", 100.0, -5)]
    value, out = process_stock(products)
    assert value == 0
    assert "p1" in out


def test_invalid_price_string():
    products = [("p1", "abc", 2)]
    value, _ = process_stock(products)
    assert value == 0