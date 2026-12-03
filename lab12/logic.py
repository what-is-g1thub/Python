REQUIRED_KEYS = ("id", "title", "category", "amount", "completed")


def validate_records(records):
    if not isinstance(records, list):
        raise ValueError("Корень должен быть списком")
    seen = set()
    for index, record in enumerate(records, start=1):
        if not isinstance(record, dict):
            raise ValueError(f"Запись {index}: должен быть объект")
        for key in REQUIRED_KEYS:
            if key not in record:
                raise ValueError(f"Запись {index}: нет ключа {key}")
        if type(record["id"]) is not int or record["id"] <= 0:
            raise ValueError(f"Запись {index}: id — положительное целое")
        if record["id"] in seen:
            raise ValueError(f"Запись {index}: повторный id")
        seen.add(record["id"])
        for key in ("title", "category"):
            if not isinstance(record[key], str) or not record[key].strip():
                raise ValueError(f"Запись {index}: {key} — непустая строка")
        if type(record["amount"]) is not int or record["amount"] < 0:
            raise ValueError(f"Запись {index}: amount — целое >= 0")
        if type(record["completed"]) is not bool:
            raise ValueError(f"Запись {index}: completed — bool")
    return True


def next_id(records):
    return max((record["id"] for record in records), default=0) + 1


def add_record(records, title, category, amount):
    """Добавляет запись, возвращает её."""
    record = {
        "id": next_id(records),
        "title": title.strip(),
        "category": category.strip(),
        "amount": amount,
        "completed": False,
    }
    records.append(record)
    return record


def find_records(records, query):
    needle = query.strip().lower()
    if not needle:
        return []
    return [r for r in records if needle in r["title"].lower()]


def set_completed(records, record_id, completed):
    for record in records:
        if record["id"] == record_id:
            record["completed"] = completed
            return True
    return False


def delete_record(records, record_id):
    for index, record in enumerate(records):
        if record["id"] == record_id:
            del records[index]
            return True
    return False


def statistics(records):
    total = len(records)
    completed = sum(1 for r in records if r["completed"])
    by_category = {}
    for record in records:
        by_category[record["category"]] = (
            by_category.get(record["category"], 0) + record["amount"]
        )
    return {
        "total": total,
        "completed": completed,
        "not_completed": total - completed,
        "amount_sum": sum(r["amount"] for r in records),
        "by_category": dict(sorted(by_category.items())),
    }
