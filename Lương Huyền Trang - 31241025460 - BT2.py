# 1. Write a Python program to calculate the length of a string.
s=input("enter a string")
print ("the length of the string:" , len(s))
# 2. Write a Python program to count the number of characters (character frequency) in a string.
# Sample String : google.com'
# Expected Result : {'g': 2, 'o': 3, 'l': 1, 'e': 1, '.': 1, 'c': 1, 'm': 1}
s="google.com"
freq = {}
for ch in s: freq[ch] = freq.get(ch, 0) + 1
print(freq)
# 3. Write a Python program to get a string made of the first 2 and last 2 characters of a given
# string. If the string length is less than 2, return the empty string instead.
# Sample String : 'w3resource'
# Expected Result : 'w3ce'
# Sample String : 'w3'
# Expected Result : 'w3w3'
# Sample String : ' w'
# Expected Result : Empty String
def string_both_ends(s):
 if len(s) < 2:
  return ""
 return s[:2] + s[-2:]
print(string_both_ends("w3resource"))
print(string_both_ends("w3"))
print(string_both_ends("w"))
# 4. Write a Python program to get a string from a given string where all occurrences of its first
# char have been changed to '$', except the first char itself.
# Sample String : 'restart'
# Expected Result : 'resta$t'
def replace_char(s):
  return s[0] + s[1:].replace(s[0], "$")
print(replace_char("restart"))
# 5. Write a Python program to get a single string from two given strings, separated by a space and
# swap the first two characters of each string.
# Sample String : 'abc', 'xyz'
# Expected Result : 'xyc abz'
def swap_chars(a, b):
    return b[:2] + a[2:] + " " + a[:2] + b[2:]
print(swap_chars("abc", "xyz"))
# 6. Write a Python program to add 'ing' at the end of a given string (length should be at least 3). If
# the given string already ends with 'ing', add 'ly' instead. If the string length of the given string is
# less than 3, leave it unchanged.
# Sample String : 'abc'
# Expected Result : 'abcing'
# Sample String : 'string'
# Expected Result : 'stringly'
def add_ing(s):
    if len(s) < 3:
        return s
    elif s.endswith("ing"):
        return s + "ly"
    else:
        return s + "ing"
print(add_ing("abc"))
print(add_ing("string"))
print(add_ing("hi"))
# 7. Write a Python program to find the first appearance of the substrings 'not' and 'poor' in a given
# string. If 'not' follows 'poor', replace the whole 'not'...'poor' substring with 'good'. Return the
# resulting string.
# Sample String : 'The lyrics is not that poor!'
# 'The lyrics is poor!'
# Expected Result : 'The lyrics is good!'
# 'The lyrics is poor!'
# Bài 7
def not_poor(s):
    not_index = s.find("not")
    poor_index = s.find("poor")
    if not_index != -1 and poor_index != -1 and not_index < poor_index:
        return s[:not_index] + "good" + s[poor_index+4:]
    return s
print(not_poor("The lyrics is not that poor!"))
print(not_poor("The lyrics is poor!"))
# 8. Write a Python function that takes a list of words and return the longest word and the length
# of the longest one.
# Sample Output:
# Longest word: Exercises
# Length of the longest word: 9
def longest_word(words):
    longest = max(words, key=len)
    return longest, len(longest)
words_list = ["AAA", "Exercises", "Monday"]
word, length = longest_word(words_list)
print("Longest word:", word)
print("Length of the longest word:", length)
# 9. Write a Python program to remove the nth index character from a nonempty string.
def remove_char(s, n):
    return s[:n] + s[n+1:]
print(remove_char("Python", 0))
print(remove_char("Python", 3))
# 10. Write a Python program to change a given string to a newly string where the first and last
# chars have been exchanged.
def exchange_chars(s):
    if len(s) <= 1:
        return s
    return s[-1] + s[1:-1] + s[0]
print(exchange_chars("Python"))
print(exchange_chars("a"))
# 11. Write a Python program to remove characters that have odd index values in a given string.
# Bài 10
def exchange_chars(s):
    if len(s) <= 1:
        return s
    return s[-1] + s[1:-1] + s[0]
print(exchange_chars("Python"))
print(exchange_chars("a"))
# 12. Write a Python program to count the occurrences of each word in a given sentence.
# Bài 12
def word_count(sentence):
    words = sentence.split()
    freq = {}
    for w in words:
        freq[w] = freq.get(w, 0) + 1
    return freq
print(word_count("Think out-side the box"))
# 13. Write a Python script that takes input from the user and displays that input back in upper
# and lower cases.
s = input("Enter a string: ")
print("Uppercase:", s.upper())
print("Lowercase:", s.lower())
# 14. Write a Python program that accepts a comma-separated sequence of words as input and
# prints the distinct words in sorted form (alphanumerically).
# Sample Words : red, white, black, red, green, black
# Expected Result : black, green, red, white,red
words = input("Enter comma-separated words: ")
word_list = words.split(",")
unique_words = sorted(set(word_list))
print(",".join(unique_words))
# 15. Write a Python function to create an HTML string with tags around the word(s).
# Sample function and result :
# add_tags('i', 'Python') -> '<i>Python</i>'
# add_tags('b', 'Python Tutorial') -> '<b>Python Tutorial </b>'
def add_tags(tag, word):
    return f"<{tag}>{word}</{tag}>"
print(add_tags('i', 'Python'))
print(add_tags('b', 'Python Tutorial'))
# 16. Write a Python function to insert a string in the middle of a string.
# Sample function and result :
# insert_sting_middle('[[]]<<>>', ' Python') -> [[Python]]
# insert_sting_middle('{{}}', 'PHP') -> {{PHP}}
def insert_string_middle(container, word):
    return container[:len(container)//2] + word + container[len(container)//2:]
print(insert_string_middle("[[]]", "Python"))
print(insert_string_middle("{{}}", "PHP"))
# 17. Write a Python function to get a string made of 4 copies of the last two characters of a
# specified string (length must be at least 2).
# Sample function and result :
# insert_end('Python') -> onononon
# insert_end('Exercises') -> eseseses
def insert_end(s):
    return s[-2:] * 4
print(insert_end("Python"))
print(insert_end("Exercises"))
# 18. Write a Python function to get a string made of the first three characters of a specified string.
# If the length of the string is less than 3, return the original string.
# Sample function and result :
# first_three('ipy') -> ipy
# first_three(' python') -> pyt
def first_three(s):
    return s if len(s) < 3 else s[:3]
print(first_three("ipy"))
print(first_three("python"))
# 19. Write a Python program to get the last part of a string before a specified character.
# https://www.w3resource.com/python-exercises
# https://www.w3resource.com/python
def substring_before_char(s, ch):
    return s.rsplit(ch, 1)[0]
print(substring_before_char("https://www.w3resource.com/python-exercises", "/"))
print(substring_before_char("https://www.w3resource.com/python", "/"))
# 20. Write a Python function to reverse a string if its length is a multiple of 4.
def reverse_if_multiple_of_4(s):
    if len(s) % 4 == 0:
        return s[::-1]
    return s
print(reverse_if_multiple_of_4("abcd"))
print(reverse_if_multiple_of_4("python"))
# 21. Write a Python function to convert a given string to all uppercase if it contains at least 2
# uppercase characters in the first 4 characters.
def to_upper_if_condition(s):
    first_four = s[:4]
    uppercase_count = sum(1 for ch in first_four if ch.isupper())
    if uppercase_count >= 2:
        return s.upper()
    return s
print(to_upper_if_condition("PyThon"))
print(to_upper_if_condition("java"))
# 22.Write a Python program to sort a string lexicographically.
s = "python"
sorted_s = "".join(sorted(s))
print(sorted_s)
# 23. Write a Python program to remove a newline in Python.
s = "Hello\nWorld"
print(s.replace("\n", ""))
# 24. Write a Python program to check whether a string starts with specified characters.
s = "Python"
print(s.startswith("Py"))
print(s.startswith("Java"))
# 25. Write a Python program to create a Caesar encryption.
# Note : In cryptography, a Caesar cipher, also known as Caesar's cipher, the shift cipher, Caesar's
# code or Caesar shift, is one of the simplest and most widely known encryption techniques. It is a
# type of substitution cipher in which each letter in the plaintext is replaced by a letter some fixed
# number of positions down the alphabet. For example, with a left shift of 3, D would be replaced
# by A, E would become B, and so on. The method is named after Julius Caesar, who used it in his
# private correspondence.
def caesar_encrypt(text, shift):
    result = ""
    for char in text:
        if char.isalpha():  # chỉ xử lý chữ cái
            base = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - base + shift) % 26 + base)
        else:
            result += char
    return result

def caesar_decrypt(text, shift):
    return caesar_encrypt(text, -shift)

plaintext = "Hello World"
shift = 3

encrypted = caesar_encrypt(plaintext, shift)
decrypted = caesar_decrypt(encrypted, shift)

print("Plaintext :", plaintext)
print("Encrypted :", encrypted)
print("Decrypted :", decrypted)
# 26. Write a Python program to display formatted text (width=50) as output.
import textwrap
s = "Python is a hard programming language that is difficult to learn."
print(textwrap.fill(s, width=50))
# 27. Write a Python program to remove existing indentation from all of the lines in a given text.
import textwrap
s = """
        Python is hard.
        It is hard.
        Difficult to learn.
"""
print(textwrap.dedent(s))
# 28. Write a Python program to add prefix text to all of the lines in a string.
import textwrap
s = "Python\nis\nfun"
print(textwrap.indent(s, prefix=">>> "))
# 29. Write a Python program to set the indentation of the first line.
s = "Python is a hard programming language."
print("   " + s)
# 30. Write a Python program to print the following numbers up to 2 decimal places.
num = 3.14159265
print(format(num, ".2f"))
# 31. Write a Python program to print the following numbers up to 2 decimal places with a sign.
num1 = 123.456
num2 = -123.456
print(format(num1, "+.2f"))  # +123.46
print(format(num2, "+.2f"))
# 32. Write a Python program to print the following positive and negative numbers with no
# decimal places.
num1 = 25.75
num2 = -25.75
print(format(num1, ".0f"))  # 26
print(format(num2, ".0f"))
# 33. Write a Python program to print the following integers with zeros to the left of the specified
# width.
num = 7
print(format(num, "05d"))
# 34. Write a Python program to print the following integers with '*' to the right of the specified
# width.
num = 3007
print(format(num, "<5"))
print(format(num, "*<5"))
# 35. Write a Python program to display a number with a comma separator.
num = 1234567890
print(format(num, ","))
# 36. Write a Python program to format a number with a percentage.
num = 0.756
print(format(num, ".2%"))
# 37. Write a Python program to display a number in left, right, and center aligned with a width of
num = 123
print(format(num, "<10"))
print(format(num, ">10"))
print(format(num, "^10"))
# 38. Write a Python program to count occurrences of a substring in a string.
text = "hello World, hello python, hello ai"
substring = "hello"
count = text.count(substring)
print("Number of occurences:", count)
# 39. Write a Python program to reverse a string.
text = "Python"
reversed_text = text[::-1]
print("Reversed string:", reversed_text)
# 40. Write a Python program to reverse words in a string.
text = "Hello World"
words = text.split()
reversed_words = " ".join(words[::-1])
print("Reverse words:", reversed_words)
# 41. Write a Python program to strip a set of characters from a string.
def strip_chars(s, chars):
    return ''.join(c for c in s if c not in chars)

text = "hello world"
chars_to_remove = "oe"
print(strip_chars(text, chars_to_remove))
# 42. Write a Python program to count repeated characters in a string.
# Sample string: 'thequickbrownfoxjumpsoverthelazydog'
# Expected output :
# o 4
# e 3
# u 2
# h 2
# r 2
# t 2
from collections import Counter

def count_repeated(s):
    counter = Counter(s)
    for char, count in counter.items():
        if count > 1:
            print(char, count)

sample = 'thequickbrownfoxjumpsoverthelazydog'
count_repeated(sample)
# 43. Write a Python program to print the square and cube symbols in the area of a rectangle and
# the volume of a cylinder.
# Sample output:
# The area of the rectangle is 1256.66cm2
# The volume of the cylinder is 1254.725cm3
import math

# Rectangle area
length = 35.45
width = 35.45
area = length * width
print(f"The area of the rectangle is {area:.2f}cm²")

# Cylinder volume
radius = 10
height = 4
volume = math.pi * radius**2 * height
print(f"The volume of the cylinder is {volume:.3f}cm³")
# 44. Write a Python program to print the index of a character in a string.
# Sample string: w3resource
# Expected output:
# Current character w position at 0
# Current character 3 position at 1
# Current character r position at 2
# - - - - - - - - - - - - - - - - - - - - - - - - -
# Current character c position at 8
# Current character e position at 9
def print_char_index(s):
    for index, char in enumerate(s):
        print(f"Current character {char} position at {index}")

sample = "W3resource"
print_char_index(sample)
# 45. Write a Python program to check whether a string contains all letters of the alphabet.
import string

def contains_all_letters(s):
    alphabet = set(string.ascii_lowercase)
    return alphabet <= set(s.lower())

print(contains_all_letters("The quick brown fox jumps over the lazy dog"))  # True
print(contains_all_letters("Hello World"))  # False
# 46. Write a Python program to convert a given string into a list of words.
# Sample Output:
# ['The', 'quick', 'brown', 'fox', 'jumps', 'over', 'the', 'lazy', 'dog.']
# ['The', 'quick', 'brown', 'fox', 'jumps', 'over', 'the', 'lazy', 'dog.']
def string_to_list(s):
    return s.split()

sample = "The quick brown fox jumps over the lazy dog"
print(string_to_list(sample))
# 47. Write a Python program to lowercase the first n characters in a string.
def lowercase_n(s, n):
    return s[:n].lower() + s[n:]

print(lowercase_n("HELLOWorld", 5))
# 48. Write a Python program to swap commas and dots in a string.
# Sample string: "32.054,23"
# Expected Output: "32,054.23"
def swap_commas_dots(s):
    return s.replace(',', 'temp').replace('.', ',').replace('temp', '.')

sample = "32.054,23"
print(swap_commas_dots(sample))
# 49. Write a Python program to count and display vowels in text.
def count_vowels(s):
    vowels = "aeiouAEIOU"
    result = {v: s.count(v) for v in vowels if v in s}
    for k, v in result.items():
        print(f"{k}: {v}")

text = "The quick brown fox jumps over the lazy dog"
count_vowels(text)
# 50. Write a Python program to split a string on the last occurrence of the delimiter.
def split_last(s, delimiter):
    parts = s.rsplit(delimiter, 1)
    return parts

text = "Python-is-a-hard-language"
print(split_last(text, "-"))
