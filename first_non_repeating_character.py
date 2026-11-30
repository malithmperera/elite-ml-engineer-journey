def first_non_repeating_character(input_string):
    for char in input_string:
        char_count = 0
        for c in input_string:
            if c == char:
                char_count += 1
        if char_count == 1:
            return char
    return None
word = "swiss"
result = first_non_repeating_character(word)
print(f"The first non-repeating character in '{word}' is: {result}")


def first_non_repeating_character(word):
    frequency = {}

    for char in word:
        if char in frequency:
            frequency[char] += 1
        else:
            frequency[char] = 1

    for char in word:
        if frequency[char] == 1:
            return char

    return None

print(first_non_repeating_character("hello"))