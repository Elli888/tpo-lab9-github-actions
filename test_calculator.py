import pytest
from calculator import Calculator

@pytest.mark.parametrize('a,b,expected', [(2,3,5),(-5,2,-3),(0,0,0),(0.1,0.2,0.3)])
def test_add(a,b,expected):
    assert Calculator.add(a,b) == pytest.approx(expected)

@pytest.mark.parametrize('a,b,expected', [(7,2,5),(-5,-2,-3),(1.5,0.5,1)])
def test_subtract(a,b,expected):
    assert Calculator.subtract(a,b) == pytest.approx(expected)

@pytest.mark.parametrize('a,b,expected', [(6,4,24),(-2,3,-6),(0,100,0)])
def test_multiply(a,b,expected):
    assert Calculator.multiply(a,b) == pytest.approx(expected)

@pytest.mark.parametrize('a,b,expected', [(20,4,5),(-8,2,-4),(1,2,0.5)])
def test_divide(a,b,expected):
    assert Calculator.divide(a,b) == pytest.approx(expected)

@pytest.mark.parametrize('a', [0, 2, -5])
def test_division_by_zero(a):
    with pytest.raises(ZeroDivisionError, match='Деление на ноль'):
        Calculator.divide(a,0)

@pytest.mark.parametrize('n,expected', [(-7,False),(0,False),(1,False),(2,True),(3,True),(4,False),(17,True),(25,False),(97,True),(100,False)])
def test_prime(n,expected):
    assert Calculator.is_prime_number(n) is expected

@pytest.mark.parametrize('value', [1.5,'17',True,None])
def test_prime_wrong_type(value):
    with pytest.raises(TypeError):
        Calculator.is_prime_number(value)
