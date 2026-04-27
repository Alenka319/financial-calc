import pytest
from calculator import (
    calculate_simple_interest,
    calculate_compound_interest,
    calculate_tax
)

# ------------------ Simple Interest Tests ------------------
def test_simple_interest_positive():
    assert calculate_simple_interest(1000, 5, 2) == 100.0
    assert calculate_simple_interest(500, 10, 3) == 150.0

def test_simple_interest_zero():
    assert calculate_simple_interest(0, 5, 2) == 0.0
    assert calculate_simple_interest(1000, 0, 2) == 0.0
    assert calculate_simple_interest(1000, 5, 0) == 0.0

def test_simple_interest_negative():
    with pytest.raises(ValueError, match="неотрицательными"):
        calculate_simple_interest(-1000, 5, 2)
    with pytest.raises(ValueError, match="неотрицательными"):
        calculate_simple_interest(1000, -5, 2)
    with pytest.raises(ValueError, match="неотрицательными"):
        calculate_simple_interest(1000, 5, -2)


# ------------------ Compound Interest Tests ------------------
def test_compound_interest_positive():
    # Ежегодное начисление
    assert calculate_compound_interest(1000, 5, 2) == pytest.approx(1102.5)
    # Ежеквартальное начисление (n=4)
    assert calculate_compound_interest(1000, 5, 2, n=4) == pytest.approx(1104.486, abs=0.01)

def test_compound_interest_zero():
    assert calculate_compound_interest(0, 5, 2) == 0.0
    assert calculate_compound_interest(1000, 0, 2) == 1000.0
    assert calculate_compound_interest(1000, 5, 0) == 1000.0

def test_compound_interest_negative():
    with pytest.raises(ValueError, match="неотрицательными"):
        calculate_compound_interest(-1000, 5, 2)
    with pytest.raises(ValueError, match="неотрицательными"):
        calculate_compound_interest(1000, -5, 2)
    with pytest.raises(ValueError, match="неотрицательными"):
        calculate_compound_interest(1000, 5, -2)

def test_compound_interest_invalid_n():
    with pytest.raises(ValueError, match="целым положительным"):
        calculate_compound_interest(1000, 5, 2, n=0)
    with pytest.raises(ValueError, match="целым положительным"):
        calculate_compound_interest(1000, 5, 2, n=-1)
    with pytest.raises(ValueError, match="целым положительным"):
        calculate_compound_interest(1000, 5, 2, n=2.5)


# ------------------ Tax Tests ------------------
def test_tax_positive():
    assert calculate_tax(1000, 13) == 130.0
    assert calculate_tax(500, 20) == 100.0

def test_tax_zero():
    assert calculate_tax(1000, 0) == 0.0
    assert calculate_tax(0, 13) == 0.0

def test_tax_invalid_rate():
    with pytest.raises(ValueError, match="tax_rate должен быть между 0 и 100"):
        calculate_tax(1000, -5)
    with pytest.raises(ValueError, match="tax_rate должен быть между 0 и 100"):
        calculate_tax(1000, 101)