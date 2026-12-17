"""Главное меню для самостоятельной работы (Задания 1-3)."""

from geometry import circle_area, rectangle_area, triangle_area
from exponentiation import power_recursive, power_iterative, benchmark


def get_positive_float(prompt: str) -> float:
    """Безопасный ввод положительного числа с повторным запросом при ошибке."""
    while True:
        try:
            val = float(input(prompt))
            if val <= 0:
                print("Число должно быть строго больше нуля!")
                continue
            return val
        except ValueError:
            print("Ошибка ввода! Пожалуйста, введите корректное число.")


def geometry_menu():
    """Подменю геометрических расчётов."""
    print("\nГЕОМЕТРИЧЕСКИЕ РАСЧЁТЫ")
    print("1. Площадь круга")
    print("2. Площадь прямоугольника")
    print("3. Площадь треугольника")
    print("0. Назад в главное меню")

    choice = input("Выберите действие: ").strip()

    try:
        if choice == "1":
            r = get_positive_float("Введите радиус: ")
            print(f"Площадь круга: {circle_area(r):.4f}")
        elif choice == "2":
            a = get_positive_float("Введите сторону A: ")
            b = get_positive_float("Введите сторону B: ")
            print(f"Площадь прямоугольника: {rectangle_area(a, b):.4f}")
        elif choice == "3":
            base = get_positive_float("Введите основание: ")
            h = get_positive_float("Введите высоту: ")
            print(f"Площадь треугольника: {triangle_area(base, h):.4f}")
        elif choice == "0":
            return
        else:
            print("Неверный выбор!")
    except ValueError as e:
        print(f"Ошибка вычисления: {e}")


def power_menu():
    """Подменю возведения в степень."""
    print("\nВОЗВЕДЕНИЕ В СТЕПЕНЬ")
    print("1. Рекурсивный расчёт")
    print("2. Итеративный расчёт")
    print("3. Сравнение производительности")
    print("0. Назад в главное меню")

    choice = input("Выберите действие: ").strip()
    if choice == "0":
        return
    try:
        base = float(input("Введите основание: "))
        exp = int(input("Введите показатель степени (целое число): "))

        if choice == "1":
            print(f"Результат (рекурсия): {power_recursive(base, exp)}")
        elif choice == "2":
            print(f"Результат (итерация): {power_iterative(base, exp)}")
        elif choice == "3":
            print("Запуск бенчмарка (10000 итераций)...")
            res = benchmark(base, exp)
            for method, time_val in res.items():
                print(f"  {method}: {time_val}")
        else:
            print("Неверный выбор!")
    except (ValueError, RecursionError) as e:
        print(f"Ошибка: {e}")


def main():
    """Основной цикл программы с главным меню."""
    while True:
        print("\n" + "=" * 40)
        print("САМОСТОЯТЕЛЬНАЯ РАБОТА (ЛР 8)")
        print("=" * 40)
        print("1. Геометрические расчёты")
        print("2. Возведение в степень")
        print("0. Выход из программы")

        choice = input("\nВыберите раздел: ").strip()

        if choice == "1":
            geometry_menu()
        elif choice == "2":
            power_menu()
        elif choice == "0":
            print("До свидания! Работа завершена.")
            break
        else:
            print("Неверный выбор. Попробуйте снова.")


if __name__ == "__main__":
    main()
