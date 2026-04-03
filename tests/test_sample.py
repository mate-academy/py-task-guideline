# tests/test_sample.py
from app.main import count_occurrences

def test_count_occurrences_list():
    data = [1, 2, 2, 3, 2, 4]
    target = 2
    assert count_occurrences(data, target) == 3

def test_count_occurrences_string():
    data = "banana"
    target = "a"
    assert count_occurrences(data, target) == 3

def test_count_occurrences_empty_list():
    data = []
    target = 1
    assert count_occurrences(data, target) == 0

def test_count_occurrences_empty_string():
    data = ""
    target = "a"
    assert count_occurrences(data, target) == 0

def test_count_occurrences_not_found():
    data = [1, 2, 3]
    target = 4
    assert count_occurrences(data, target) == 0
