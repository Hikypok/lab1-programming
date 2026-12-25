TASKS_FILE = "tasks.txt"


def load_tasks() -> list[str]:
    """Загружает список задач из файла."""
    try:
        with open(TASKS_FILE, "r", encoding="utf-8") as f:
            return [line.strip() for line in f if line.strip()]
    except FileNotFoundError:
        return []


def save_tasks(tasks: list[str]) -> None:
    """Сохраняет актуальный список задач в файл."""
    with open(TASKS_FILE, "w", encoding="utf-8") as f:
        for task in tasks:
            f.write(task + "\n")


def add_task() -> None:
    """Добавляет новую задачу со статусом 'не выполнено'."""
    text = input("Введите текст новой задачи: ")
    tasks = load_tasks()
    tasks.append(f"[ ] {text}")
    save_tasks(tasks)
    print("Задача добавлена!")


def complete_task(index: int) -> None:
    """Отмечает задачу как выполненную ([X])."""
    tasks = load_tasks()
    if 0 <= index < len(tasks):
        tasks[index] = tasks[index].replace("[ ]", "[X]", 1)
        save_tasks(tasks)
        print("Задача отмечена как выполненная!")
    else:
        print("Неверный номер задачи.")


def show_tasks() -> None:
    """Выводит пронумерованный список всех задач."""
    tasks = load_tasks()
    if not tasks:
        print("Список задач пуст.")
        return
    print("\nВаши задачи:")
    for i, task in enumerate(tasks):
        print(f"{i+1}. {task}")


# Простое меню для демонстрации работы
if __name__ == "__main__":
    while True:
        print("\n1. Показать задачи  2. Добавить  3. Выполнить  4. Выход")
        choice = input("Выбор: ")
        if choice == "1":
            show_tasks()
        elif choice == "2":
            add_task()
        elif choice == "3":
            show_tasks()
            idx = int(input("Номер задачи: ")) - 1
            complete_task(idx)
        elif choice == "4":
            break
