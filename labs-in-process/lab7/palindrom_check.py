import re


def is_palindrome(text: str) -> bool:
    # Функция проверяет, является ли строка палиндромом
    # [^\w] читается как «Найти любой символ, который НЕ является буквой, цифрой или подчеркиванием»
    # re.sub(..., '', ...): Функция замены. Она находит все мусорные символы и заменяет их на пустую строку
    cleaned = re.sub(r"[^\w]", "", text.lower())
    return cleaned == cleaned[::-1]  # если текст равен перевернутому, вывод True


# Тесты
tests = [
    "А роза упала на лапу Азора",
    "Madam, I'm Adam",
    "Hello, World!",
    "12321",
    "racecar",
]
for text in tests:
    result = "палиндром" if is_palindrome(text) else "не палиндром"
    print(f"'{text}' - {result}")
