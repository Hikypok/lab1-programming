def safe_read(filename: str) -> list[str]:
    """Безопасно читает файл построчно.
    При любой ошибке возвращает пустой список и печатает предупреждение.
    """
    try:
        with open(filename, "r", encoding="utf-8") as f:
            return f.readlines()
    except FileNotFoundError:
        print(f"Файл '{filename}' не найден. Проверьте путь.")
    except PermissionError:
        print(f"Нет прав на чтение файла '{filename}'.")
    except UnicodeDecodeError:
        print(f"Ошибка кодировки при чтении '{filename}'.")
    except Exception as e:
        print(f"Неизвестная ошибка чтения '{filename}': {e}")
    return []


# Пример использования
data = safe_read("nonexistent_file.txt")
print(f"Получено строк: {len(data)}")  # Выведет 0 и сообщение об ошибке
