import re


# создаем функцию, явно указывая типы входных и выходных данных
def count_words(text: str) -> int:
    """функция возвращает количество слов в тексте"""
    # .split() разбивает текст на список подстрок
    # len() считает количество элементов в списке
    return len(text.split())


# использование
text = input("Введите текст: ")
print(f"Количество слов: {count_words(text)}")


def count_words_clean(text: str) -> int:
    # функция подсчитывает слова, игнорируя пунктуаци
    #  \b\w+\b находит последовательности букв/цифр, ограниченные границами слов.
    words = re.findall(r"\b\w+\b", text)
    return len(words)  # len() считает количество элементов в списке


print(f"Слов (с пунктуацией): {count_words(text)}")
print(f"Слов (без пунктуации): {count_words_clean(text)}")
