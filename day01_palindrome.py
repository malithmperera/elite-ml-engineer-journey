word = input("Enter a word: ")

def is_palindrome(word):
    left  = 0
    right = len(word) - 1
    while left < right:
        if word[left].isalnum() != True:
            left += 1
        elif word[right].isalnum() != True:
            right -= 1
        else:
            if word[left].casefold() != word[right].casefold(): 
                print(f"Mismatch found: {word[left]} != {word[right]}")   
                return False
            left += 1
            right -= 1
    return True

if is_palindrome(word):
    print("is a palindrome.")
else:
    print("is not a palindrome.")