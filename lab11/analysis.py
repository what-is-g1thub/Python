def validate_todos(data):
    if not isinstance(data, list):
        raise ValueError("Корень должен быть списком")
    seen = set()
    for index, item in enumerate(data, start=1):
        if not isinstance(item, dict):
            raise ValueError(f"Запись {index}: должен быть объект")
        for key in ("id", "userId", "title", "completed"):
            if key not in item:
                raise ValueError(f"Запись {index}: нет ключа {key}")
        if type(item["id"]) is not int or item["id"] <= 0:
            raise ValueError(f"Запись {index}: id должен быть положительным int")
        if item["id"] in seen:
            raise ValueError(f"Запись {index}: повторный id")
        seen.add(item["id"])
        if type(item["userId"]) is not int or item["userId"] <= 0:
            raise ValueError(f"Запись {index}: userId должен быть положительным int")
        if not isinstance(item["title"], str) or not item["title"].strip():
            raise ValueError(f"Запись {index}: title должен быть непустой строкой")
        if type(item["completed"]) is not bool:
            raise ValueError(f"Запись {index}: completed должен быть bool")
    return True


def completion_counts(todos):
    counts = {}
    for todo in todos:
        user = todo["userId"]
        counts.setdefault(user, 0)
        if todo["completed"]:
            counts[user] += 1
    return counts


def top_users(counts):
    if not counts:
        return []
    best = max(counts.values())
    if best == 0:
        return []
    return sorted(user for user, value in counts.items() if value == best)


def leader_task_ids(todos):
    leaders = set(top_users(completion_counts(todos)))
    return [todo["id"] for todo in todos if todo["userId"] in leaders and todo["completed"]]


def select_tasks(todos, user_id, parameter=None):
    """Вариант 11: завершённые задачи пользователя с подстрокой в названии."""
    result = []
    needle = parameter.lower() if parameter else ""
    for todo in todos:
        if todo["userId"] != user_id:
            continue
        if not todo["completed"]:
            continue
        if needle and needle not in todo["title"].lower():
            continue
        result.append(todo)
    return result
