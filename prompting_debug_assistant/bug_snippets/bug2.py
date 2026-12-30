def get_last_n_items(items, n):
    result = []
    if n <= 0:
        return result
    start = len(items) - n + 1
    for i in range(start, len(items)):
        result.append(items[i])
    return result

fruits = ["apple", "banana", "cherry", "date"]
print(get_last_n_items(fruits, 2))
print(get_last_n_items(fruits, len(fruits)))
