def count_character(input_string, character):
    count = 0
    for char in input_string:
        if char == character:
            count += 1
    return count


result  = count_character("programming", "m")
print(f"Number of occurrences of 'm': {result}")