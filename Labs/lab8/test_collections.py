from collections_lab import (
    word_counts,
    common_topics,
    all_topics,
    totals_by_category,
    titles_in_category,
    sorted_totals
)


assert word_counts("Python, python! SQL") == {
    "python": 2,
    "sql": 1
}

assert word_counts("!!!") == {}
assert word_counts("") == {}
assert word_counts("Python Python Python") == {
    "python": 3
}


first = ["python", "sql", "python"]
second = ["sql", "git"]

assert common_topics(first, second) == ["sql"]
assert all_topics(first, second) == ["git", "python", "sql"]

assert common_topics([], ["python", "sql"]) == []
assert all_topics([], ["python", "sql"]) == ["python", "sql"]

assert common_topics(["python"], []) == []
assert all_topics(["python"], []) == ["python"]


records = [
    {"title": "A", "category": "основное", "amount": 4},
    {"title": "B", "category": "дополнительное", "amount": 2},
    {"title": "C", "category": "основное", "amount": 3}
]

original = [record.copy() for record in records]

assert totals_by_category(records) == {
    "основное": 7,
    "дополнительное": 2
}

assert records == original

assert titles_in_category(records, "основное") == ["A", "C"]
assert titles_in_category(records, "дополнительное") == ["B"]
assert titles_in_category(records, "нет") == []

assert records == original
assert totals_by_category([]) == {}
assert titles_in_category([], "основное") == []


assert sorted_totals(records) == [
    ("основное", 7),
    ("дополнительное", 2)
]



shopping = [
    {"title": "Хлеб", "category": "основное", "amount": 55},
    {"title": "Молоко", "category": "основное", "amount": 89},
    {"title": "Шоколад", "category": "дополнительное", "amount": 120},
    {"title": "Мыло", "category": "бытовое", "amount": 75},
    {"title": "Чай", "category": "дополнительное", "amount": 160}
]

shopping_original = [record.copy() for record in shopping]

assert totals_by_category(shopping) == {
    "основное": 144,
    "дополнительное": 280,
    "бытовое": 75
}

assert titles_in_category(shopping, "основное") == [
    "Хлеб", "Молоко"
]

assert titles_in_category(shopping, "дополнительное") == [
    "Шоколад", "Чай"
]

assert titles_in_category(shopping, "бытовое") == ["Мыло"]

assert sorted_totals(shopping) == [
    ("дополнительное", 280),
    ("основное", 144),
    ("бытовое", 75)
]

assert shopping == shopping_original

print("Все проверки пройдены")
