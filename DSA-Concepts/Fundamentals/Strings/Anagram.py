# Checking Anagrams Using Character Frequency

def is_anagram(str1, str2):

    str1 = str1.replace(" ", "").lower()
    str2 = str2.replace(" ", "").lower()

    # Different lengths cannot be anagrams
    if len(str1) != len(str2):
        return False

    freq = {}

    # Count characters in first string
    for char in str1:
        freq[char] = freq.get(char, 0) + 1

    # Compare characters with second string
    for char in str2:

        if char not in freq:
            return False

        if freq[char] == 0:
            return False

        freq[char] -= 1

    return True


print(is_anagram("listen", "silent"))
print(is_anagram("hello", "world"))
print(is_anagram("Dormitory", "Dirty room"))