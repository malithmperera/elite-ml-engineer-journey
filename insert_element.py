def insert_element(lst, index, element):
    if index < 0 or index > len(lst):
        raise IndexError("Index out of bounds")
    lst[len(lst):] = [0]  
    for i in range(len(lst) - 1, index, -1):
        lst[i] = lst[i - 1] 
    lst[index] = element
    return lst

numbers = [10, 20, 30, 40, 50]
result = insert_element(numbers, 2, 25)
print(result)