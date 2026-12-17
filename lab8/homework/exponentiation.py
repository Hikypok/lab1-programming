"""Модуль возведения в степень: рекурсия, итерация и сравнение."""

import time


def power_recursive(base: float, exp: int) -> float:
    """Рекурсивное возведение числа в целую степень."""
    if exp == 0:  # любое число в нулевой степени равно 1
        return 1
    if exp < 0:  # отрицательные степени всегда переворачивают число
        return 1 / power_recursive(base, -exp)
    return base * power_recursive(base, exp - 1)


def power_iterative(base: float, exp: int) -> float:
    """Итеративное возведение числа в целую степень."""
    if exp == 0:  # любое число в нулевой степени равно 1
        return 1
    result = 1.0
    n = abs(exp)  # берёт модуль пοкaзaтeля
    for _ in range(n):
        result *= base
    # если число с отрицательной степенью  переворачиваем число
    return result if exp >= 0 else 1 / result


def benchmark(base: float, exp: int, iterations: int = 10000) -> dict:
    """Сравнивает производительность трёх методов возведения в степень."""
    methods = {
        "Рекурсия": lambda: power_recursive(base, exp),
        "Итерация": lambda: power_iterative(base, exp),
        "Встроенная (**)": lambda: base**exp,
    }

    results = {}
    for name, func in methods.items():
        start = time.perf_counter()  # засекаем точное время начала
        for _ in range(iterations):
            func()  # выполняем тестируемую функцию iterations раз (по умолчанию 10 000)
        # Вычисляем разницу между текущим временем и временем старта.
        elapsed = time.perf_counter() - start
        results[name] = f"{elapsed:.4f} сек"

    return results
