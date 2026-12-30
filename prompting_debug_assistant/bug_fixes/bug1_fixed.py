def calculate_average(numbers):
    total = 0
    for num in numbers:
        total += num
    if len(numbers) == 0:
        return 0
    average = total / len(numbers)
    return average

data = [10, 20, 30, 40]
print("Average:", calculate_average(data))
print("Empty list:", calculate_average([]))
