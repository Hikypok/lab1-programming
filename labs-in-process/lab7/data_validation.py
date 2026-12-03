import re


def validate_email(email: str) -> bool:
    # проверка email на корректность
    # [\w.+-]+@ - имя пользователя и собачка
    # [\w-]+\.[\w.-]+$ - домен, точка и зона (например, example.com)
    pattern = r"^[\w.+-]+@[\w-]+\.[\w.-]+$"
    return bool(re.match(pattern, email))


def validate_phone(phone: str) -> bool:
    # проверка российского телефона на корректность
    # \+?7 - код страны (+7 или 7)
    # \(?\d{3}\)? - код оператора в скобках или без (999)
    # \d{3}[\s-]?\d{2}[\s-]?\d{2}$ - 7 цифр номера с разделителями (123-45-67)
    pattern = r"^\+?7[\s-]?\(?\d{3}\)?[\s-]?\d{3}[\s-]?\d{2}[\s-]?\d{2}$"
    return bool(re.match(pattern, phone))


def validate_url(url: str) -> bool:
    # Проверка корректности URL
    # https?:// — протокол http или https
    # [\w.-]+\.[a-z]{2,} — домен и зона (минимум 2 буквы)
    # (/[\w./-]*)? — опциональный путь после домена
    pattern = r"^https?://[\w.-]+\.[a-z]{2,}(/[\w./-]*)?$"
    return bool(re.match(pattern, url))


# Тестовые данные: (тип проверки, значение, функция-валидатор)
tests = [
    ("email", "ivan@example.com", validate_email),  # Корректный email
    ("email", "invalid@", validate_email),  # Некорректный (нет домена)
    ("phone", "+7 (999) 123-45-67", validate_phone),  # Корректный российский номер
    ("url", "https://example.com", validate_url),  # Корректный URL
    ("url", "not-a-url", validate_url),  # Некорректный URL
]
# Проходим по всем тестам и выводим результат
for type_, value, validator in tests:
    # Если валидатор вернул True - ставим галочку, иначе крестик
    result = "V" if validator(value) else "X"
    print(f"{result} {type_}: {value}")
