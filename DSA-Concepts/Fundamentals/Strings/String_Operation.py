# Common String Operations in Python

text = "  Hello Python World  "

# Length
print("Length:", len(text))

# Uppercase and Lowercase
print("Uppercase:", text.upper())
print("Lowercase:", text.lower())

# Removing Extra Spaces
print("Strip:", text.strip())

# Replacing a Word
print("Replace:", text.replace("Python", "Java"))

# Splitting a String
sentence = "Python is easy to learn"
words = sentence.split()
print("Split:", words)

# Joining Strings
joined = "-".join(words)
print("Join:", joined)

# Finding a Substring
print("Find Python:", sentence.find("Python"))

# Counting Characters
word = "banana"
print("Count of a:", word.count("a"))

# Checking Starting and Ending
filename = "article.txt"
print("Starts with article:", filename.startswith("article"))
print("Ends with txt:", filename.endswith(".txt"))

# Membership Operator
print("Python" in sentence)
print("Java" in sentence)