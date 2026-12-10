def sum_divisors(n, i):  # Считаем сумму делителей
    if i == 1:  # Если дошли до 1
        return 1  # 1 - всегда делитель
    if n % i == 0:  # Если i делитель
        return i + sum_divisors(n, i - 1)  # Прибавляем i
    else:  # Если не делитель
        return sum_divisors(n, i - 1)  # Просто идем дальше
def is_perfect_number(n):  # Проверка на совершенство
    if n <= 1:  # 1 и меньше - не совершенные
        return False
    return sum_divisors(n, n - 1) == n  # Сравниваем сумму с числом
print(is_perfect_number(6))  # True
print(is_perfect_number(28)) # True
print(is_perfect_number(12)) # False