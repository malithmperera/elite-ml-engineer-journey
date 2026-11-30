def find_maximum(arr):
    if not arr:
        return None
    max_value = arr[0]
    for num in arr:
        if num > max_value:
            max_value = num
    return max_value

numbers = [12, 45, 7, 89, 23]
print(find_maximum(numbers))