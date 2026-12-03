from collections_lab import (
    word_counts, common_topics, all_topics,
    totals_by_category, titles_in_category,
    sorted_totals_pairs, records,
)

# word_counts
assert word_counts("Python, python! SQL") == {"python": 2, "sql": 1}
assert word_counts("!!!") == {}
assert word_counts("") == {}
assert word_counts("  ") == {}

# множества
assert common_topics(["python", "sql", "python"], ["sql", "git"]) == ["sql"]
assert all_topics(["python", "sql", "python"], ["sql", "git"]) == ["git", "python", "sql"]
assert common_topics([], ["sql", "git"]) == []
assert all_topics([], ["sql", "git"]) == ["git", "sql"]

# вариант 11
assert totals_by_category(records) == {"лиственные": 5, "суккуленты": 9, "цветущие": 1}
assert titles_in_category(records, "лиственные") == ["Монстера", "Фикус"]
assert titles_in_category(records, "нет") == []
assert totals_by_category([]) == {}

# доп: пары по убыванию суммы, затем по имени
assert sorted_totals_pairs(records) == [
    ("суккуленты", 9), ("лиственные", 5), ("цветущие", 1)
]
assert sorted_totals_pairs([]) == []

# сохранность исходных записей
snapshot = [record.copy() for record in records]
totals_by_category(records)
titles_in_category(records, "лиственные")
sorted_totals_pairs(records)
assert records == snapshot

print("Все проверки работы 8 пройдены")
