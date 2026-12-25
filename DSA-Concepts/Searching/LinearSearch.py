# Linear Search
def linear_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i

    return -1


# Test case
arr = [18, 7, 25, 42, 12, 30]

result = linear_search(arr, 42)

print("Index:", result)

# Output:
# Index: 3
