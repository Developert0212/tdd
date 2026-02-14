import pytest
from app.number import validate_number

def test_digits_only():
    """Un número con caracteres no numéricos debe ser inválido."""
    assert validate_number("1234") is True
    assert validate_number("12a4") is False
    assert validate_number("12 4") is False
    assert validate_number("!234") is False

def test_length():
    """Un número con longitud diferente a 4 debe ser inválido."""
    assert validate_number("123") is False
    assert validate_number("12345") is False
    assert validate_number("1234") is True

def test_unique_digits():
    """Un número con dígitos repetidos debe ser inválido."""
    assert validate_number("1234") is True
    assert validate_number("1123") is False
    assert validate_number("1223") is False
    assert validate_number("1233") is False