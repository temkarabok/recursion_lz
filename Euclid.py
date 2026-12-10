def gcd(a, b):  #Функция НОД
    if b == 0:  #Если b равно 0
        return a  #Возвращаем a
    return gcd(b, a % b)  #Рекурсия: gcd(b, остаток)
print(gcd(56, 98))  #Выведет 14