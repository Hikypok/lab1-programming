def fibonacci():
    """Бесконечный генератор числа Фибоначчи"""
    a, b = 0, 1
    while True:
        yield a  # возвращает a и замирает
        a, b = b, a + b


# Использование:
fib = fibonacci()
print("Первые 10 чисел Фибоначчи:")
for _ in range(10):
    print(next(fib), end=" ")
print()
