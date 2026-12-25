def prime_generator():
    """Бесконечный генератор простых чисел."""
    num = 2
    while True:
        # Проверяем, делится ли число на что-то кроме 1 и себя
        is_prime = all(num % i != 0 for i in range(2, int(num**0.5) + 1))
        if is_prime:
            yield num  # Возвращаем простое число и ждем следующего запроса
        num += 1


# Вывод первых 20 простых чисел
print("Первые 20 простых чисел:")
gen = prime_generator()
for _ in range(20):
    print(next(gen), end=" ")
