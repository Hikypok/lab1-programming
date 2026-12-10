"""Модуль математических функций"""


def gcd(a: int, b: int) -> int:
    """вычисляет НОД двух чисел (алгоритм Евклида)"""
    while b != 0:
        a, b = b, a % b
    return a


def lcm(a: int, b: int) -> int:
    """вычисляет НОК двух чисел"""
    return abs(a * b) // gcd(a, b)


def is_perfect(k: int) -> bool:
    """проверяет, является ли число k совершенным"""
    # совершенным называют число, сумма делителей которого равна самому числу
    if k < 1:
        # исключаю отрицательные числа и ноль
        return False
    # нахождение суммы делителей числа k:
    div_sum = sum(i for i in range(1, k) if k % i == 0)
    return k == div_sum
