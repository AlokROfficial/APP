from calculator import add, subtract, divide
import pytest

def test_add_positive_number():
    assert add(2,3)==5
def test_add_negative_number():
    assert add(-2,-3)==-5
def test_divide():
    assert divide(10,2)==5
def test_divide_by_zero():
    with pytest.raises(ZeroDivisionError):
        divide(10,0)