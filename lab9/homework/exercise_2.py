text1 = "Python это отличный язык программирования"
text2 = "Java тоже хороший язык, но Python популярнее"

# Создаем множества уникальных слов (дубликаты удаляются автоматически)
words1 = set(text1.lower().replace(",", "").split())
words2 = set(text2.lower().replace(",", "").split())

# Находим пересечение множеств (общие элементы)
common = words1 & words2

print(f"Слова в тексте 1: {words1}")
print(f"Слова в тексте 2: {words2}")
print(f"Общие слова: {common}")
