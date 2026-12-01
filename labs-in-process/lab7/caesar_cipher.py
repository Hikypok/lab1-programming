def caesar_cipher(text: str, shift: int) -> str:
    result = []
    for char in text:
        if char.isalpha():
            # Определяем начало алфавита (A/a) в зависимости от регистра буквы
            base = ord("A") if char.isupper() else ord("a")
            # (ord(char) - base) — переводим букву в число от 0 до 25
            # + shift - делаем сдвиг
            # % 26 - зацикливаем алфавит (если вышли за Z, возвращаемся к A)
            shifter = (ord(char) - base + shift) % 26 + base
            result.append(chr(shifter))
        else:
            result.append(char)  # пробелы, знаки оставляем как есть
    return "".join(result)  # Склеиваем список символов в одну строку


# Шифрование
original = "Bye-bye, World!"
# Сдвигаем на 3 буквы вправо
encrypted = caesar_cipher(original, 3)
print(f"Оригинал: {original}")
print(f"Зашифровано: {encrypted}")

# Дешифрование
# Cдвигаем в обратную сторону на 3 буквы
decrypted = caesar_cipher(encrypted, -3)
print(f"Расшифровка: {decrypted}")
