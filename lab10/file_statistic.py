def analyze_numbers(filename: str) -> dict:
    """Анализирует числовые данные из файла и возвращает статистику."""
    numbers = []  # Список для хранения корректных чисел
    try:
        # Открываем файл в текстовом режиме с кодировкой UTF-8
        with open(filename, "r", encoding="utf-8") as file:
            for line in file:
                try:
                    # Пытаемся преобразовать строку в число (float)
                    num = float(line.strip())
                    numbers.append(num)
                except ValueError:
                    # Если строка не является числом, пропускаем её и уведомляем
                    print(f"Пропущено некорректное значение: {line.strip()}")
    except FileNotFoundError:
        # Возвращаем словарь с ошибкой, если файл не существует
        return {"error": "Файл не найден"}
    # Проверяем, удалось ли найти хотя бы одно число
    if not numbers:
        return {"error": "Нет корректных чисел"}
    # Формируем итоговый словарь со статистикой
    return {
        "sum": sum(numbers),  # Сумма всех чисел
        "average": sum(numbers) / len(numbers),  # Среднее арифметическое
        "max": max(numbers),  # Максимальное значение
        "min": min(numbers),  # Минимальное значение
    }


# Вызов функции и вывод результата анализа
print(analyze_numbers("numbers.txt"))
