def count_consonants(text):
    count = 0

    for ch in text.lower():
        if ch.isalpha() and ch not in "aeiou":
            count += 1

    return count

word = input("Enter a string: ")

print("Consonants:", count_consonants(word))

def reverse_string(text):
    result = ""

    for ch in text:
        result = ch + result

    return result

word = input("Enter a string: ")

print("Reversed:", reverse_string(word))

def longest_word(sentence):
    words = sentence.split()

    if not words:
        return ""

    longest = words[0]

    for word in words:
        if len(word) > len(longest):
            longest = word

    return longest

sentence = input("Enter sentence: ")

print("Longest word:", longest_word(sentence))

def anagram(a, b):
    a = a.replace(" ", "").lower()
    b = b.replace(" ", "").lower()

    return sorted(a) == sorted(b)

s1 = input("Enter first string: ")
s2 = input("Enter second string: ")

if anagram(s1, s2):
    print("Anagrams")
else:
    print("Not anagrams")

def word_count(sentence, target):
    words = sentence.lower().split()
    return words.count(target.lower())

sentence = input("Enter sentence: ")
target = input("Enter word to search: ")

print("Occurrence:", word_count(sentence, target))
