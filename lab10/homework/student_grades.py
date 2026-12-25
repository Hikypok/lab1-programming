import csv
from collections import defaultdict


def calculate_averages(filename: str = "grades.csv") -> None:
    """Вычисляет средний балл каждого студента из CSV-файла."""
    student_grades: dict[str, list[int]] = defaultdict(list)

    try:
        with open(filename, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                name = row["ФИО"]
                grade = int(row["Оценка"])
                student_grades[name].append(grade)

        print("Средние баллы студентов:")
        for name, grades in student_grades.items():
            avg = sum(grades) / len(grades)
            print(f"{name}: {avg:.2f}")

    except FileNotFoundError:
        print(f"Файл {filename} не найден!")


calculate_averages()
