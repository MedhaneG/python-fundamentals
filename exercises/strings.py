"""String manipulation exercises."""


def reverse_string(s: str) -> str:
    """Reverse a string without using slicing."""
    result = ""
    for char in s:
        result = char + result
    return result


def is_palindrome(s: str) -> bool:
    """Check if a string is a palindrome (case-insensitive)."""
    cleaned = s.lower().replace(" ", "")
    return cleaned == cleaned[::-1]


def count_vowels(s: str) -> int:
    """Count the number of vowels in a string."""
    return sum(1 for c in s if c.lower() in "aeiou")


def caesar_cipher(text: str, shift: int) -> str:
    """Encrypt text using Caesar cipher."""
    result = []
    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            shifted = (ord(char) - base + shift) % 26 + base
            result.append(chr(shifted))
        else:
            result.append(char)
    return "".join(result)


def most_frequent_char(s: str) -> str:
    """Find the most frequently occurring character."""
    if not s:
        return ""
    freq = {}
    for char in s:
        freq[char] = freq.get(char, 0) + 1
    return max(freq, key=freq.get)


def is_anagram(s1: str, s2: str) -> bool:
    """Check if two strings are anagrams."""
    return sorted(s1.lower().replace(" ", "")) == sorted(s2.lower().replace(" ", ""))


def compress_string(s: str) -> str:
    """Run-length encode a string. 'aaabbc' -> 'a3b2c1'."""
    if not s:
        return ""
    result = []
    count = 1
    for i in range(1, len(s)):
        if s[i] == s[i-1]:
            count += 1
        else:
            result.append(f"{s[i-1]}{count}")
            count = 1
    result.append(f"{s[-1]}{count}")
    compressed = "".join(result)
    return compressed if len(compressed) < len(s) else s


def title_case(s: str) -> str:
    """Convert to title case, handling edge cases."""
    minor_words = {"a", "an", "the", "in", "on", "at", "to", "for", "of", "and", "but", "or"}
    words = s.lower().split()
    result = []
    for i, word in enumerate(words):
        if i == 0 or word not in minor_words:
            result.append(word.capitalize())
        else:
            result.append(word)
    return " ".join(result)
