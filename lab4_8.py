def flatten_list(nested_list):
    result = []
    for item in nested_list:
        if type(item) is list:
            result.extend(flatten_list(item))
        else:
            result.append(item)
    return result

def test_flatten_list():
    assert flatten_list([1,2,3,[4,5,[6]]]) == [1,2,3,4,5,6]
    assert flatten_list([1, 2, 3, [4, 5, [6,[[7]]]]]) == [1, 2, 3, 4, 5, 6,7]

def test_empty_list():
    assert flatten_list([]) == []

def test_empty_sublist():
    assert flatten_list([1,2,[]]) == [1,2]
    assert flatten_list([1,2,[[3,4,[]]]]) == [1,2,3,4]

def test_flatten_deep_list():
    assert flatten_list([[[[[[[[[1,2,[[[3,[[[4]]]]]]]]]]]]]]])==[1,2,3,4]
    assert flatten_list([[[[[[[[[1, 2, [[[3, [[[4,5,[[[[[[[[[[[6]]]]]]]]]]]]]]]]]]]]]]]]]]) == [1, 2, 3, 4,5,6]