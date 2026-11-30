def linear_search(arr, target):
    
    for index in range(len(arr)):
        if arr[index] == target:
            return index
    return -1

numbers = [12, 45, 7, 89, 23]
target = 89

print(linear_search(numbers, target))