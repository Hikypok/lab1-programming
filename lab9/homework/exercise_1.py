# Словарь для хранения инвентаря: {название: количество}
inventory: dict[str, int] = {}


def add_item(name: str, quantity: int) -> None:
    """Добавляет товар или увеличивает его количество."""
    # get возвращает текущее кол-во или 0, если товара нет
    inventory[name] = inventory.get(name, 0) + quantity
    print(f"Добавлено: {name} ({quantity} шт.)")


def remove_item(name: str, quantity: int) -> None:
    """Удаляет товар или уменьшает количество."""
    if name in inventory:
        if inventory[name] > quantity:
            inventory[name] -= quantity
            print(f"Удалено: {name} ({quantity} шт.)")
        else:
            del inventory[name]
            print(f"Товар '{name}' полностью удален.")
    else:
        print(f"Товар '{name}' не найден в инвентаре.")


# Тестирование
add_item("Яблоко", 10)
add_item("Банан", 5)
remove_item("Яблоко", 3)
print(f"Текущий инвентарь: {inventory}")
