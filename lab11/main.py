import json
from pathlib import Path
from analysis import (
    validate_todos, completion_counts, top_users,
    leader_task_ids, select_tasks,
)


def read_user_id():
    """Положительный целый user_id с повторным вводом."""
    while True:
        text = input("user_id (положительное целое): ").strip()
        try:
            user_id = int(text)
        except ValueError:
            print("Нужно целое число")
            continue
        if user_id <= 0:
            print("Значение должно быть больше нуля")
            continue
        return user_id


def read_needle():
    """Непустая подстрока после strip() с повторным вводом (вариант 11)."""
    while True:
        needle = input("Подстрока в названии (непустая): ").strip()
        if needle:
            return needle
        print("Строка не должна быть пустой")


def main():
    folder = Path(__file__).resolve().parent
    source = folder / "todos.json"
    try:
        with open(source, "r", encoding="utf-8") as file:
            data = json.load(file)
        validate_todos(data)
    except FileNotFoundError:
        print("Файл todos.json не найден")
        return
    except json.JSONDecodeError as error:
        print(f"Некорректный JSON: {error}")
        return
    except ValueError as error:
        print(f"Ошибка структуры: {error}")
        return
    except (UnicodeError, OSError) as error:
        print(f"Ошибка доступа/кодировки: {error}")
        return

    counts = completion_counts(data)
    print("Количества:", counts)
    print("Лидеры:", top_users(counts))

    with open(folder / "leaders.json", "w", encoding="utf-8") as file:
        json.dump(leader_task_ids(data), file, ensure_ascii=False, indent=2)

    user_id = read_user_id()
    needle = read_needle()
    selected = select_tasks(data, user_id, needle)
    with open(folder / "selected.json", "w", encoding="utf-8") as file:
        json.dump(selected, file, ensure_ascii=False, indent=2)
    print("Выбрано:", [item["id"] for item in selected])


if __name__ == "__main__":
    main()
