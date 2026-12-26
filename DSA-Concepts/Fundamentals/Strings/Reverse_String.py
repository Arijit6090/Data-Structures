# Reversing a String

# Method 1: Using Slicing
def reverse_slicing(text):
    return text[::-1]


# Method 2: Using a Loop
def reverse_loop(text):
    result = []

    for i in range(len(text) - 1, -1, -1):
        result.append(text[i])

    return "".join(result)


word = "Python"

print("Original:", word)
print("Reversed using slicing:", reverse_slicing(word))
print("Reversed using loop:", reverse_loop(word))