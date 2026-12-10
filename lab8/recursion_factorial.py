def factorial(num: int) -> int:
    """Вычисляет факториал числа num рекурсивно"""
    if num < 1:
        return 1
    # использую рекурсию - вывожу функцию внутри функции
    # умножаю число num на функцию от числа, уменьшенного на 1
    return num * factorial(num - 1)


def iter_factorial(num: int) -> int:
    """Итеративная версия"""
    res = 1
    # перемножаю все значения до данного числа включительно
    for i in range(1, num + 1):
        res *= i
    return res


print(factorial(19))
print(iter_factorial(19))
