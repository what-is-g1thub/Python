from logic import (
    validate_records, add_record, find_records,
    set_completed, delete_record, statistics, next_id,
)

records = [
    {"id": 1, "title": "Монстера", "category": "лиственные", "amount": 3, "completed": False},
    {"id": 2, "title": "Алоэ", "category": "суккуленты", "amount": 4, "completed": True},
]
validate_records(records)
stats = statistics(records)
assert stats == {
    "total": 2, "completed": 1, "not_completed": 1,
    "amount_sum": 7, "by_category": {"лиственные": 3, "суккуленты": 4},
}
assert next_id(records) == 3

new = add_record(records, "  Орхидея ", "цветущие", 1)
assert new["id"] == 3 and new["title"] == "Орхидея" and new["completed"] is False

assert [r["id"] for r in find_records(records, "ал")] == [2]
assert find_records(records, "   ") == []
assert set_completed(records, 3, True) is True
assert set_completed(records, 999, True) is False
assert delete_record(records, 999) is False

assert statistics([]) == {
    "total": 0, "completed": 0, "not_completed": 0,
    "amount_sum": 0, "by_category": {},
}

for bad in (
    "not a list",
    [{"id": 1, "title": "x", "category": "y", "amount": 0}],
    [{"id": 1, "title": "x", "category": "y", "amount": -1, "completed": False}],
    [{"id": True, "title": "x", "category": "y", "amount": 1, "completed": False}],
    [{"id": 1, "title": "x", "category": "y", "amount": 1, "completed": 0}],
    [{"id": 1, "title": "x", "category": "y", "amount": 1, "completed": False},
     {"id": 1, "title": "z", "category": "w", "amount": 1, "completed": True}],
):
    try:
        validate_records(bad)
    except ValueError:
        pass
    else:
        assert False, f"Ожидался ValueError для {bad!r}"

print("Все проверки логики пройдены")
