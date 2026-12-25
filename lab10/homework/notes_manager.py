def add_note(filename: str = "notes.txt") -> None:
    """Запрашивает текст заметки и добавляет его в конец файла."""
    note = input("Введите текст заметки: ")
    # Режим 'a' создает файл, если его нет, и дописывает в конец
    with open(filename, "a", encoding="utf-8") as f:
        f.write(note + "\n")
    print(f"Заметка сохранена в {filename}")


def read_notes(filename: str = "notes.txt") -> None:
    """Читает и выводит все заметки из файла."""
    try:
        with open(filename, "r", encoding="utf-8") as f:
            notes = f.readlines()
            if not notes:
                print("Список заметок пуст.")
            else:
                print("Ваши заметки:")
                for i, note in enumerate(notes, 1):
                    print(f"{i}. {note.strip()}")
    except FileNotFoundError:
        print("Файл с заметками пока не создан.")


# Тестирование
add_note()
read_notes()
