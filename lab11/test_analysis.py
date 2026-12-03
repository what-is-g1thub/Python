import json
from analysis import (
    validate_todos, completion_counts, top_users,
    leader_task_ids, select_tasks,
)

with open("todos.json", encoding="utf-8") as file:
    todos = json.load(file)

validate_todos(todos)
assert completion_counts(todos) == {5: 2, 10: 2}
assert top_users(completion_counts(todos)) == [5, 10]
assert leader_task_ids(todos) == [1, 3, 4, 5]

# вариант 11: завершённые + подстрока "и" у user 5
assert [t["id"] for t in select_tasks(todos, 5, "и")] == [5]
assert [t["id"] for t in select_tasks(todos, 5, "И")] == [5]  # без регистра
assert [t["id"] for t in select_tasks(todos, 5, "xyz")] == []
assert [t["id"] for t in select_tasks(todos, 999, "и")] == []

# пустой и только невыполненные
assert top_users(completion_counts([])) == []
assert top_users(completion_counts([{"id":1,"userId":1,"title":"x","completed":False}])) == []

# ошибки валидации
for bad in (
    {"a": 1},
    [{"id": 1, "userId": 1, "title": "x", "completed": "false"}],
    [{"id": True, "userId": 1, "title": "x", "completed": True}],
    [{"id": 1, "title": "x", "completed": True}],
    [{"id": 1, "userId": 1, "title": "x", "completed": True},
     {"id": 1, "userId": 2, "title": "y", "completed": True}],
):
    try:
        validate_todos(bad)
    except ValueError:
        pass
    else:
        assert False, f"Ожидался ValueError для {bad!r}"

print("Все проверки работы 11 пройдены")
