def filter_errors(source: str = "app.log", dest: str = "errors_only.log") -> None:
    """Копирует в новый файл только строки, содержащие ERROR."""
    count = 0
    try:
        with open(source, "r", encoding="utf-8") as src, open(
            dest, "w", encoding="utf-8"
        ) as dst:
            for line in src:
                if "ERROR" in line:
                    dst.write(line)
                    count += 1
        print(f"Найдено ошибок: {count}. Результат в {dest}")
    except FileNotFoundError:
        print("Исходный лог-файл не найден!")


filter_errors()
