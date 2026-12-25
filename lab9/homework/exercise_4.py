def invert_dict(original: dict) -> dict:
    """Инвертирует словарь, группируя дубликаты значений в списки."""
    # Для каждого уникального значения v собираем все ключи k, где original[k] == v
    return {
        v: [k for k, val in original.items() if val == v]
        for v in set(original.values())
    }


# Тест с дубликатами
data = {"a": 1, "b": 2, "c": 1, "d": 3}
print(invert_dict(data))
# Вывод: {1: ['a', 'c'], 2: ['b'], 3: ['d']}
