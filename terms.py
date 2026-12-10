def partitions(n, min_val=1):  # Разбиваем число
    if n == 0:  # Если число кончилось
        return [[]]  # Возвращаем пустое разбиение
    result = []  # Список результатов
    for i in range(n, min_val - 1, -1):  # Идем от n вниз
        for p in partitions(n - i, i):  # Рекурсия для остатка
            result.append([i] + p)  # Добавляем i к разбиению
    return result  # Возвращаем все варианты
print(partitions(4))