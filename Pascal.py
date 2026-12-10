def pascal_triangle(n):  # Строим треугольник
    if n == 1:  # Первая строка
        return [[1]]  # Возвращаем [[1]]
    prev = pascal_triangle(n - 1)  # Берем предыдущий уровень
    last_row = prev[-1]  # Последняя строка
    new_row = [1]  # Новая строка начинается с 1
    for i in range(len(last_row) - 1):  # Идем по строке
        new_row.append(last_row[i] + last_row[i + 1])  # Сумма двух соседей
    new_row.append(1)  # Заканчивается на 1
    prev.append(new_row)  # Добавляем строку
    return prev  # Возвращаем треугольник

result = pascal_triangle(10)  # Получаем треугольник
for row in result:  # Проходим по каждой строке
    print(row)  # Печатаем строку с новой строки