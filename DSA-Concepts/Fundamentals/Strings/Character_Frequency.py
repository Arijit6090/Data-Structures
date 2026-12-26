# Character Frequency in a String

def char_frequency(text):
    freq = {}

    for char in text:
        freq[char] = freq.get(char, 0) + 1

    return freq


# Finding First Non-Repeating Character
def first_non_repeating(text):
    freq = char_frequency(text)

    for char in text:
        if freq[char] == 1:
            return char

    return None


word = "aabbcde"

print("Character Frequency:")
print(char_frequency(word))

print("First Non-Repeating Character:")
print(first_non_repeating(word))