def count_numbers(data):
    if not data:#список пустой, возвращаем 0
        return 0
    total = 0
    for i in data:
        if type(i) == list:  # Если элемент — вложенный список
            total += count_numbers(i)  # Рекурсивно считаем числа внутри него
        else:
            total += 1
    return total
print("count_numbers([2, [5, 7], [], [9, [1, 3]]]) ->", count_numbers([2, [5, 7], [], [9, [1, 3]]]))
print("count_numbers([]) ->", count_numbers([]))
print("count_numbers([[], [[]]]) ->", count_numbers([[], [[]]]))
print("count_numbers([1, [2, [3]], 4]) ->", count_numbers([1, [2, [3]], 4]))

