def factorial(n):
    # Base case: stops the recursion
    if n <= 1:
        return 1
    # Recursive case: breaks down the problem
    return n * factorial(n - 1)

print(factorial(5))  # Output: 120
