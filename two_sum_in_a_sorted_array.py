def two_sum(numbers, target):
    left = 0
    right = len(numbers) - 1

    while left < right:
        current_sum = numbers[left] + numbers[right]

        if current_sum == target:
            return [numbers[left], numbers[right]]

        elif current_sum < target:
            left += 1

        else:
            right -= 1

    return None

def two_sum_all(numbers, target):
    left = 0
    right = len(numbers) - 1
    result = []

    while left < right:
        current_sum = numbers[left] + numbers[right]

        if current_sum == target:
            result.append([numbers[left], numbers[right]])
            left += 1
            right -= 1
        elif current_sum < target:
            left += 1
        else:
            right -= 1

    return result


numbers = [1,2,4,6,8,9]
target = 10

print(two_sum(numbers, target))
print(two_sum_all(numbers, target))
