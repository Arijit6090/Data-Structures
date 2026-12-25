"""Insertion and deletion examples using NumPy."""

import numpy as np


def insert_at(array, index, value):
    """Insert value before index. Returns a new array. Time: O(n)."""
    if index < 0 or index > len(array):
        raise IndexError("Insertion index out of range")
    return np.insert(array, index, value)


def append_element(array, value):
    """Append value at the end. Returns a new array. Time: O(n)."""
    return np.append(array, value)


def delete_at(array, index):
    """Delete the element at index. Returns a new array. Time: O(n)."""
    if index < 0 or index >= len(array):
        raise IndexError("Deletion index out of range")
    return np.delete(array, index)


def delete_first_value(array, value):
    """Delete the first occurrence of value; raise ValueError if absent."""
    matching_indices = np.where(array == value)[0]
    if matching_indices.size == 0:
        raise ValueError(f"{value!r} is not present in the array")
    return np.delete(array, matching_indices[0])


def main():
    numbers = np.array([10, 20, 30, 40])
    print("Original array:", numbers)

    numbers = insert_at(numbers, 0, 5)
    print("After inserting 5 at the beginning:", numbers)

    numbers = insert_at(numbers, 2, 15)
    print("After inserting 15 at index 2:", numbers)

    numbers = append_element(numbers, 50)
    print("After appending 50:", numbers)

    numbers = delete_at(numbers, 2)
    print("After deleting the element at index 2:", numbers)

    numbers = delete_first_value(numbers, 40)
    print("After deleting the first value 40:", numbers)


if __name__ == "__main__":
    main()
