def sum_digits(num: int) -> int:
    """нахождение суммы цифр числа"""
    if num < 10:
        # если число состоит из одной цифры, возвращаем его
        return num
    # num % 10 - последняя цифра числа(разряд единиц)
    # sum_digits(num // 10) - вызов функции без последней цифры числа
    return num % 10 + sum_digits(num // 10)


def reverse_string(s: str) -> str:
    """переворачивает строку"""
    if len(s) <= 1:
        # при длине 1 и меньше выводим эту же строку
        return s
    # вызываем функцию
    return reverse_string(s[1:]) + s[0]


def is_palindrome(s: str) -> bool:
    """проверка палиндрома"""
    if len(s) <= 1:  # если длина строки 1 или меньше - это палиндром
        return True
    if s[0] != s[-1]:  # проверяем совпадают ли первый и последний символы строки
        return False
    # вызов функции со строкой без первого и последнего символа
    return is_palindrome(s[1:-1])


def binary_search(arr, target, low=0, high=None):
    """бинарный поиск"""
    if high is None:
        # при первом вызове задаем правую границу как конец массива
        high = len(arr) - 1
    # базовый случай рекурсии: границы пересеклись, элемент не найден
    if low > high:
        return -1
    mid = (low + high) // 2
    if arr[mid] == target:
        # мы нашли искомый элемент
        return mid
    elif arr[mid] < target:
        # искомое число больше середины, значит ищем в правой половине
        return binary_search(arr, target, mid + 1, high)
    else:
        # искомое число меньше середины, значит ищем в левой половине
        return binary_search(arr, target, low, mid - 1)


# тестирование функций
print(sum_digits(12345))  # Ожидается: 15
print(reverse_string("Python"))  # Ожидается: nohtyP
print(is_palindrome("racecar"))  # Ожидается: True
print(binary_search([1, 2, 3, 4, 5], 3))  # Ожидается: 2 (индекс элемента)
