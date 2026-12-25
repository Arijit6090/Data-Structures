# Binary Search (Recursive)
def binary_search_recursive(arr, target, low, high):

    # Base Case
    if low > high:
        return -1

    mid = (low + high) // 2

    if arr[mid] == target:
        return mid

    elif arr[mid] < target:
        return binary_search_recursive(arr, target, mid + 1, high)

    else:
        return binary_search_recursive(arr, target, low, mid - 1)


# Test case
arr = [7, 12, 18, 25, 30, 42, 55]

result = binary_search_recursive(arr, 42, 0, len(arr) - 1)

print("Index:", result)

# Output:
# Index: 5
