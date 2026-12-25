# Binary Search (Iterative)
def binary_search_iterative(arr, target):
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2

        if arr[mid] == target:
            return mid

        elif arr[mid] < target:
            low = mid + 1

        else:
            high = mid - 1

    return -1


# Test case
arr = [7, 12, 18, 25, 30, 42, 55]

result = binary_search_iterative(arr, 42)

print("Index:", result)

# Output:
# Index: 5
