from typing import Iterable, List, Any


def batch_generator(iterable: Iterable[Any], size: int):
    """Лениво разбивает последовательность на подсписки заданного размера"""
    batch: List[Any] = []
    for item in iterable:
        batch.append(item)
        if len(batch) == size:
            yield batch  # Отдаем заполненный батч и "замираем"
            batch = []  # Начинаем собирать новый

    # Отдаем остаток, если он есть
    if batch:
        yield batch


# Пример использования
data = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
for batch in batch_generator(data, 3):
    print(batch)
# Вывод: [1, 2, 3], [4, 5, 6], [7, 8, 9], [10]
