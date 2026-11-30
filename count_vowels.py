def count_vowels(input_string): 
    vowels = "aeiouAEIOU"
    count = 0
    for char in input_string:
        if char in vowels:
            count += 1
    return count

result = count_vowels("Computer Engineering")
print(f"Number of vowels: {result}")