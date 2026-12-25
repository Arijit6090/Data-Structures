"""Linear Search and Binary Search using NumPy arrays."""

import numpy as np


def linear_search(array, target):
    """Return the first matching index, or -1 when target is absent.

    Time: O(n) worst case. Extra space: O(1).
    """
    for index in range(len(array)):
        if array[index] == target:
            return index
    return -1


def binary_search(sorted_array, target):
    """Search a sorted array and return the matching index, or -1.

    The input must already be sorted in ascending order.
    Time: O(log n). Extra space: O(1).
    """
    low = 0
    high = len(sorted_array) - 1

    while low <= high:
        mid = (low + high) // 2

        if sorted_array[mid] == target:
            return mid
        if sorted_array[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    return -1


def main():
    numbers = np.array([10, 20, 30, 40, 50, 60, 70])
    target = 60

    print("Array:", numbers)
    print("Linear Search index:", linear_search(numbers, target))
    print("Binary Search index:", binary_search(numbers, target))

    missing_value = 99
    print("\nSearching for a missing value:", missing_value)
    print("Linear Search:", linear_search(numbers, missing_value))
    print("Binary Search:", binary_search(numbers, missing_value))


if __name__ == "__main__":
    main()
