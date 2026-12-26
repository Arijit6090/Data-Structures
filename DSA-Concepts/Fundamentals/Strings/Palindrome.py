# Checking Palindrome

# Method 1: Basic Palindrome
def is_palindrome(text):
    return text == text[::-1]


# Method 2: Ignoring Spaces and Special Characters
def sentence_palindrome(text):
    cleaned = []

    for char in text:
        if char.isalnum():
            cleaned.append(char.lower())

    cleaned = "".join(cleaned)

    return cleaned == cleaned[::-1]


print(is_palindrome("madam"))
print(is_palindrome("hello"))

print(sentence_palindrome("A man, a plan, a canal: Panama"))
print(sentence_palindrome("Hello World"))