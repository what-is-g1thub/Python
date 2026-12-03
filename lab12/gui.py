"""Дополнительно к проекту: окно поиска записей (tkinter)."""
import json
import tkinter as tk
from pathlib import Path
from tkinter import ttk

from logic import validate_records, find_records


def load_data(path):
    with open(path, "r", encoding="utf-8") as file:
        records = json.load(file)
    validate_records(records)
    return records


def main():
    folder = Path(__file__).resolve().parent
    data_path = folder / "data.json"
    try:
        records = load_data(data_path)
    except FileNotFoundError:
        print("data.json не найден — создайте его через консольную версию")
        return
    except json.JSONDecodeError as error:
        print(f"Повреждённый JSON: {error}")
        return
    except ValueError as error:
        print(f"Ошибка структуры: {error}")
        return
    except (UnicodeError, OSError) as error:
        print(f"Ошибка доступа/кодировки: {error}")
        return

    root = tk.Tk()
    root.title("Поиск растений")
    value = tk.StringVar()
    result = tk.StringVar(value="Введите подстроку названия")

    def show():
        query = value.get().strip()
        if not query:
            result.set("Запрос не должен быть пустым")
            return
        found = find_records(records, query)
        if not found:
            result.set("Ничего не найдено")
            return
        lines = [
            f'{r["id"]}. {r["title"]} | {r["category"]} | {r["amount"]}'
            for r in sorted(found, key=lambda item: item["id"])
        ]
        result.set("\n".join(lines))

    ttk.Entry(root, textvariable=value).pack(padx=12, pady=8)
    ttk.Button(root, text="Найти", command=show).pack(pady=8)
    ttk.Label(root, textvariable=result, justify="left").pack(padx=12, pady=8)
    root.mainloop()


if __name__ == "__main__":
    main()
