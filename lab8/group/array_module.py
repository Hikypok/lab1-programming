def search(find, array):
    """ищет указанный элемент в массиве"""
    # Краевой случай: если передан не список/кортеж
    if not isinstance(array, (list, tuple)):
        raise TypeError(f"Ожидается список или кортеж")
    # перебираем элементы массива вместе с их индексами
    for index, el in enumerate(array):
        if el == find:  # если текущий элемент равен искомому
            return f"Элемент {find} находится в списке {array}. Его индекс - {index}"
    return f"Элемент {find} не найден в списке {array}"


def sorting(array, reverse=False):
    """сортирует массив по заданному условию"""
    # Краевой случай: проверка типа
    if not isinstance(array, (list, tuple)):
        raise TypeError(f"Ожидается список или кортеж")
    arr = array[:]  # создаём копию, чтобы не изменять исходный список
    for i in range(len(arr)):
        target_idx = i
        for j in range(i + 1, len(arr)):
            # меняем условие сравнения в зависимости от параметра reverse
            if reverse:
                if arr[j] > arr[target_idx]:
                    target_idx = j
            else:
                if arr[j] < arr[target_idx]:
                    target_idx = j
        # обмен значений на текущей позиции с найденным целевым элементом
        arr[i], arr[target_idx] = arr[target_idx], arr[i]
    return arr


def filtration(array, parameter=None):
    """фильтрует массив по заданному условию"""
    # Краевой случай: проверка типа
    if not isinstance(array, (list, tuple)):
        raise TypeError(f"Ожидается список или кортеж}")
    if parameter is None:
        # режим очистки: убираем все значения, приводимые к False
        return list(filter(None, array))
    # режим фильтрации: оставляем только те элементы, для которых parameter(el) вернёт True
    return list(filter(parameter, array))


# ПРОВЕРКА РАБОТЫ ФУНКЦИЙ
if __name__ == "__main__":
    test_data = [43, 543, 677, 67, 76, 444]

    # Проверка поиска
    print(f"Поиск 67: {search(67, test_data)}")
    print(f"Поиск 999: {search(999, test_data)}")
    # Проверка сортировки
    print(f"Сортировка: {sorting(test_data)}")
    print(f"Сортировка (reverse): {sorting(test_data, reverse=True)}")
    # Проверка фильтрации
    print(f"Четные: {filtration(test_data, lambda x: x % 2 == 0)}")
