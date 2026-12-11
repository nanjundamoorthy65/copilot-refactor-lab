
"""
main.py

A simple Python module containing sorting and mathematical
utility functions.
"""

#It has been refactored.
def bubble_sort(arr):
    """
    Sort a list of numbers in ascending order using Bubble Sort.

    Args:
        arr (list): A list of comparable elements.

    Returns:
        list: The sorted list in ascending order.

    Time Complexity:
        O(n^2)

    Space Complexity:
        O(1)
    """
    n = len(arr)

    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

    return arr


#It has been simplified.
def sum_of_squares(numbers):
    """
    Calculate the sum of the squares of all numbers.

    Args:
        numbers (list): A list of numeric values.

    Returns:
        int or float: The sum of squared values.

    Example:
        sum_of_squares([1, 2, 3]) returns 14.
    """
    return sum(num ** 2 for num in numbers)


if __name__ == "__main__":
    numbers = [64, 34, 25, 12, 22, 11, 90]

    print("Original list:", numbers)
    print("Sorted list:", bubble_sort(numbers))

    values = [1, 2, 3, 4, 5]
    print("Sum of squares:", sum_of_squares(values))
