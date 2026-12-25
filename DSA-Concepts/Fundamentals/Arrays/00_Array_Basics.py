"""Basic one-dimensional and two-dimensional NumPy array examples."""

import numpy as np


def main():
    # Create a one-dimensional array.
    numbers = np.array([10, 20, 30, 40, 50])
    print("1D array:", numbers)
    print("Type:", type(numbers))
    print("Number of elements:", numbers.size)
    print("Number of dimensions:", numbers.ndim)
    print("Shape:", numbers.shape)
    print("Data type:", numbers.dtype)

    print("\nAccess by index:", numbers[2])
    print("Last element:", numbers[-1])

    # Create a two-dimensional array (a matrix).
    matrix = np.array([[10, 20, 30], [40, 50, 60]])
    print("\n2D array:\n", matrix)
    print("Element at row 1, column 2:", matrix[1, 2])
    print("Shape of matrix:", matrix.shape)


if __name__ == "__main__":
    main()
