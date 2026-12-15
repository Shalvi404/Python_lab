def group_by_length(list_str:list):
    dict_str = {}
    if len(list_str) == 0:
        return dict_str
    for string in list_str:
        n=len(string)
        dict_str[n]=string
    return dict_str

def test_group_by_length():
    assert group_by_length(["abc","cdef","fg"]) == {3:"abc",4:"cdef",2:"fg"}
    assert group_by_length(["a", "cd", "fre"]) == {1: "a", 2: "cd", 3: "fre"}

def test_same_length():
    assert group_by_length(['a','b','c']) == {1:'c'}
    assert group_by_length(['a', 'b', 'cd']) == {1: 'b', 2: 'cd'}

def test_empty():
    assert group_by_length([]) == {}

def test_empty2():
    assert group_by_length(['a','','c']) == {1: 'c', 0: ''}
