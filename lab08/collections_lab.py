def word_counts(text):
    """Словарь «слово → количество»: нижний регистр, обрезка .,!?;:."""
    counts = {}
    for raw in text.split():
        word = raw.strip(".,!?;:").lower()
        if word:
            counts[word] = counts.get(word, 0) + 1
    return counts


def print_counts(counts):
    """Печать пар «слово → количество» по алфавиту."""
    for word in sorted(counts):
        print(f"{word}: {counts[word]}")


def common_topics(first, second):
    """Отсортированный список общих тем (множества)."""
    return sorted(set(first) & set(second))


def all_topics(first, second):
    """Отсортированный список всех уникальных тем."""
    return sorted(set(first) | set(second))


def make_record():
    """Запись-словарь и пара-кортеж (задание 3)."""
    record = {"title": "Фикус", "hours": 2}
    record["hours"] = 4
    record["completed"] = False
    pair = (record["title"], record["hours"])
    name, amount = pair
    print(f"Пара: {name}, {amount}")
    return record


# ---------- Индивидуальный вариант 11 ----------

records = [
    {"title": "Монстера", "category": "лиственные", "amount": 3},
    {"title": "Сансевиерия", "category": "суккуленты", "amount": 5},
    {"title": "Фикус", "category": "лиственные", "amount": 2},
    {"title": "Алоэ", "category": "суккуленты", "amount": 4},
    {"title": "Орхидея", "category": "цветущие", "amount": 1},
]


def totals_by_category(records):
    """Суммы amount по категориям; исходные данные не меняются."""
    totals = {}
    for record in records:
        category = record["category"]
        totals[category] = totals.get(category, 0) + record["amount"]
    return totals


def titles_in_category(records, category):
    """Названия записей указанной категории в исходном порядке."""
    return [record["title"] for record in records if record["category"] == category]


def sorted_totals_pairs(records):
    """Дополнительно: пары (категория, сумма) по убыванию суммы, затем по имени."""
    totals = totals_by_category(records)
    return sorted(totals.items(), key=lambda item: (-item[1], item[0]))


if __name__ == "__main__":
    print("== word_counts ==")
    print_counts(word_counts("Python, python! SQL"))
    print("== topics ==")
    print(common_topics(["python", "sql"], ["sql", "git"]))
    print(all_topics(["python", "sql"], ["sql", "git"]))
    print("== record ==")
    make_record()
    print("== вариант 11: сводка ==")
    for category, total in sorted(totals_by_category(records).items()):
        print(f"{category}: {total}")
    print("По убыванию суммы:", sorted_totals_pairs(records))
    query = input("Категория для поиска: ").strip()
    print("Найдено:", titles_in_category(records, query))
