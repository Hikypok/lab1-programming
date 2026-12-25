def filter_errors(filename: str) -> None:
    """Фильтрует строки файла, выводя только те, что содержат 'ERROR'."""
    try:
        # Открываю файл в текстовом режиме с кодировкой UTF-8
        with open(filename, "r", encoding="utf-8") as file:
            # enumerate(file, 1) нумерует строки начиная с 1
            for line_num, line in enumerate(file, 1):
                if "ERROR" in line:
                    print(f"Строка {line_num}: {line.strip()}")
    except FileNotFoundError:
        # Обрабатываем ситуацию, если путь к файлу неверный
        print(f"Файл {filename} не найден!!")


# Использование:
filter_errors("app.log")
