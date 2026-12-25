import re  # Модуль регулярных выражений для строгой валидации формата цены
from decimal import Decimal

# decimal - Точная арифметика для финансовых расчётов (избегает ошибок float)


def analyze_purchases(filename: str) -> None:
    """Анализирует файл покупок: считает общую сумму и находит товары дороже 1000 руб."""
    total = Decimal("0")  # Инициализация суммы точным нулём (строка важна для Decimal)
    expensive = []  # Список для хранения кортежей (название, цена) дорогих товаров
    try:
        # Открываем файл в текстовом режиме с явной кодировкой UTF-8
        with open(filename, "r", encoding="utf-8") as file:
            # enumerate(file, 1) нумерует строки начиная с 1 для понятных сообщений об ошибках
            for number, line in enumerate(file, 1):
                fields = line.strip().split(";")
                # Проверка структуры строки: должно быть ровно 2 поля, название не пустое
                if len(fields) != 2 or not fields[0].strip():
                    print(
                        f"Строка {number}: неверный формат (ожидается 'Название;Цена')."
                    )
                    continue
                # Убираем лишние пробелы у обоих полей с помощью генераторного выражения
                name, price_text = (field.strip() for field in fields)
                # Строгая валидация цены через регулярное выражение:
                # [0-9]{1,9} - от 1 до 9 цифр до точки
                # (\.[0-9]{1,2})? - опциональная точка и 1-2 цифры после неё
                # Это отсекает некорректные форматы ДО попытки преобразования
                if not re.fullmatch(r"[0-9]{1,9}(\.[0-9]{1,2})?", price_text):
                    print(f"Строка {number}: неверный формат цены '{price_text}'.")
                    continue
                # Преобразуем проверенную строку в Decimal для точных вычислений
                price = Decimal(price_text)
                total += price
                # Добавляем в список дорогих покупок, если цена превышает порог
                if price > 1000:
                    expensive.append((name, price))
    except FileNotFoundError:
        # Обработка отсутствия файла (критическая ошибка)
        print("Файл покупок не найден!")
        return
    except (OSError, UnicodeError) as error:
        # Обработка проблем с правами доступа или битой кодировкой
        print(f"Ошибка чтения файла: {error}")
        return
    # Вывод итоговой статистики
    print(f"Общая стоимость: {total:.2f} руб.")
    print("Покупки дороже 1000 рублей:")
    if not expensive:
        print("Нет таких покупок.")
    else:
        # Перебор списка дорогих товаров с форматированием вывода
        for name, price in expensive:
            print(f"{name}: {price:.2f} руб.")


# Точка входа: выполняется только при прямом запуске скрипта
if __name__ == "__main__":
    analyze_purchases("purchases.txt")
