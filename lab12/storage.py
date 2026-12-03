"""Чтение и запись JSON без консольных диалогов."""
import json


def load_records(path):
    with open(path, "r", encoding="utf-8") as file:
        return json.load(file)


def save_records(path, records):
    with open(path, "w", encoding="utf-8") as file:
        json.dump(records, file, ensure_ascii=False, indent=2)
