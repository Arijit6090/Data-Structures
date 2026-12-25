"""Traverse, access, and update elements in a NumPy array."""

import numpy as np


def traverse(array):
    """Print every element from left to right. Time: O(n)."""
    for value in array:
        print(value)


def get_element(array, index):
    """Return the element at index. Time: O(1)."""
    if index < 0 or index >= len(array):
        raise IndexError("Array index out of range")
    return array[index]


def update_element(array, index, value):
    """Update one element and return the same array. Time: O(1)."""
    if index < 0 or index >= len(array):
        raise IndexError("Array index out of range")
    array[index] = value
    return array


def main():
    numbers = np.array([10, 20, 30, 40, 50])

    print("Original array:", numbers)

    print("\nTraversal:")
    traverse(numbers)

    print("\nElement at index 2:", get_element(numbers, 2))

    update_element(numbers, 2, 300)
    print("After updating index 2:", numbers)


if __name__ == "__main__":
    main()
