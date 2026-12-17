"""Модуль геометрических вычислений с обработкой исключений."""

import math


def circle_area(radius: float, pi: float = math.pi) -> float:
    """Вычисляет площадь круга"""
    # ValueError: если радиус отрицательный или равен нулю
    if radius <= 0:
        raise ValueError(f"Радиус должен быть положительным числом, получено {radius}")
    return pi * radius**2


def rectangle_area(a: float, b: float) -> float:
    """Вычисляет площадь прямоугольника."""
    if a <= 0 or b <= 0:
        raise ValueError("Стороны прямоугольника должны быть положительными")
    return a * b


def triangle_area(base: float, height: float) -> float:
    """Вычисляет площадь треугольника по основанию и высоте."""
    if base <= 0 or height <= 0:
        raise ValueError("Основание и высота должны быть положительными")
    return 0.5 * base * height
