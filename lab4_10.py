import pytest

def divide_elements(dig_list:list, delit):
    if delit == 0:
        raise ValueError("Делитель не может быть нулем")
    new_list = []
    for element in dig_list:
        new_list.append(element / delit)
    return new_list

def test_divide_elements_positive():
    assert divide_elements([1,2,3,4,5],5) == [0.2,0.4,0.6,0.8,1]
    assert divide_elements([10, 20, 30, 40, 50, 60], 10) == [1,2,3,4,5,6]

def test_divide_elements_negative():
    assert divide_elements([-1,-2,-3,-4,-5],5) == [-0.2,-0.4,-0.6,-0.8,-1]
    assert divide_elements([10, 20, 30, 40, 50, 60], -10) == [-1, -2, -3, -4,-5, -6]
    assert divide_elements([-10, -20, -30, -40, -50, -60], -10) == [1, 2, 3, 4, 5, 6]

def test_divide_elements_drob():
    assert divide_elements([10.0,20.0,30.0], 10) == [1.0,2.0,3.0]
    assert divide_elements([5,10,15,20], 2.5) == [2,4,6,8]

def test_divide_by_zero():
    with pytest.raises(ValueError):
        divide_elements([1, 2, 3], 0)