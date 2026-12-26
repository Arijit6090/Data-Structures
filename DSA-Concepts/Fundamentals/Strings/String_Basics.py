# String Basics: Indexing, Slicing and Traversal

text = "PYTHON"

# Positive Indexing
print("First Character:", text[0])
print("Third Character:", text[2])

# Negative Indexing
print("Last Character:", text[-1])
print("Second Last Character:", text[-2])

# String Slicing
print("First Three Characters:", text[0:3])
print("Last Three Characters:", text[3:])
print("Complete String:", text[:])

# Slicing with Step
print("Alternate Characters:", text[::2])

# Traversing a String
for char in text:
    print(char)