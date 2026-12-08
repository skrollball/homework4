def count_digit(number, digit):
    if number < 10:
        return 1 if number == digit else 0
    match = 1 if number % 10 == digit else 0  # Проверяем последнюю цифру числа на совпадение с digit
    return match + count_digit(number // 10, digit)  # Складываем результат с проверкой оставшихся разрядов
print("count_digit(707170, 7) ->", count_digit(707170, 7))
print("count_digit(12121, 1) ->", count_digit(12121, 1))
print("count_digit(0, 0) ->", count_digit(0, 0))
print("count_digit(1234, 9) ->", count_digit(1234, 9))

