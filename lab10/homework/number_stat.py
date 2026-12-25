import random


def generate_and_analyze(
    input_file: str = "numbers.txt", output_file: str = "result.txt"
) -> None:
    """Генерирует числа, анализирует их и сохраняет статистику."""
    # Генерация данных
    numbers = [random.randint(1, 100) for _ in range(10)]
    with open(input_file, "w", encoding="utf-8") as f:
        for num in numbers:
            f.write(f"{num}\n")

    # Анализ
    total = sum(numbers)
    average = total / len(numbers) if numbers else 0

    # Запись результата
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(f"Сумма: {total}\n")
        f.write(f"Среднее арифметическое: {average:.2f}\n")

    print(f"Статистика записана в {output_file}")


generate_and_analyze()
