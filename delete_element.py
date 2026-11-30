
def delete_element(numbers, index):
    if index < 0 or index >= len(numbers):
        raise IndexError("Index out of bounds")
    
    for i in range(index, len(numbers) - 1):    
        numbers[i] = numbers[i + 1]           
    return numbers[:-1]

numbers = [10, 20, 30, 40, 50]
index = 2
print(delete_element(numbers, index))

