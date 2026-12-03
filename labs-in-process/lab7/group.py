# Задание 6 (в группе)
# Подсчет частоты каждой буквы (в исходном тексте или своем)
from collections import Counter


def count_letters(text):
    # Оставляем только буквы и приводим к нижнему регистру
    letters = [char.lower() for char in text if char.isalpha()]
    return Counter(letters)


# Готовый текст для второго варианта
default_text = "Привет, мир! Hello World. Это тестовый текст для проверки частоты букв"

print("1. Ввести свой текст")
print("2. Использовать готовый текст")

while True:
    try:
        choice = int(input("Введите номер варианта (1 или 2): "))
        if choice in (1, 2):
            break
        else:
            print("Вы выбрали не 1 и не 2. Попробуйте снова")
    except ValueError:
        print("Ошибка! Вы ввели не цифру")

if choice == 1:
    text = input("Введите ваш текст: ")
else:
    text = default_text
    print(f"Используется готовый текст:\n{text}")

# Подсчет и вывод
result = count_letters(text)

result = count_letters(text)
# Проверка, что в тексте есть буквы
if not result:
    print("\nВ тексте нет букв — подсчитывать нечего.")
else:
    print("\nЧастота букв:")
    for letter, count in sorted(result.items()):
        print(f"'{letter}': {count}")
