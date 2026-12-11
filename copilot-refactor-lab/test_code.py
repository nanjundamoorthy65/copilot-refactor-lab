
import pytest
from main import bubble_sort, sum_of_squares


# Tests for bubble_sort()
def test_bubble_sort_normal_list():
    assert bubble_sort([64, 34, 25, 12, 22]) == [12, 22, 25, 34, 64]


def test_bubble_sort_already_sorted():
    assert bubble_sort([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]


def test_bubble_sort_reverse_order():
    assert bubble_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]


def test_bubble_sort_empty_list():
    assert bubble_sort([]) == []


def test_bubble_sort_single_element():
    assert bubble_sort([42]) == [42]


def test_bubble_sort_duplicates():
    assert bubble_sort([4, 2, 4, 1, 2]) == [1, 2, 2, 4, 4]


def test_bubble_sort_negative_numbers():
    assert bubble_sort([-3, -1, -5, 2]) == [-5, -3, -1, 2]


# Tests for sum_of_squares()
def test_sum_of_squares_normal_numbers():
    assert sum_of_squares([1, 2, 3]) == 14


def test_sum_of_squares_empty_list():
    assert sum_of_squares([]) == 0


def test_sum_of_squares_single_number():
    assert sum_of_squares([5]) == 25


def test_sum_of_squares_negative_numbers():
    assert sum_of_squares([-2, -3]) == 13


def test_sum_of_squares_zero():
    assert sum_of_squares([0, 0, 0]) == 0


def test_sum_of_squares_floats():
    assert sum_of_squares([1.5, 2.0]) == pytest.approx(6.25)
pytest