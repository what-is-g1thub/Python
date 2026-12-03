import json
from pathlib import Path
from logic import (
    validate_records, add_record, find_records, set_completed,
    delete_record, statistics,
)
from storage import load_records, save_records

UNIT = "растений"


def show_records(records):
    if not records:
        print("Нет записей")
        return
    for record in sorted(records, key=lambda r: r["id"]):
        status = "выполнено" if record["completed"] else "не выполнено"
        print(
            f'{record["id"]}. {record["title"]} | {record["category"]} | '
            f'{record["amount"]} {UNIT} | {status}'
        )


def ask_int(prompt, minimum=0):
    while True:
        text = input(prompt).strip()
        try:
            value = int(text)
        except ValueError:
            print("Нужно целое число")
            continue
        if value < minimum:
            print(f"Значение должно быть >= {minimum}")
            continue
        return value


def ask_str(prompt):
    while True:
        text = input(prompt).strip()
        if text:
            return text
        print("Строка не должна быть пустой")


def main():
    folder = Path(__file__).resolve().parent
    data_path = folder / "data.json"

    try:
        records = load_records(data_path)
        validate_records(records)
    except FileNotFoundError:
        print("data.json не найден — начинаем с пустого списка")
        records = []
    except json.JSONDecodeError as error:
        print(f"Повреждённый JSON: {error}")
        return
    except (ValueError, UnicodeError, OSError) as error:
        print(f"Ошибка загрузки: {error}")
        return

    while True:
        print("\n1. Показать  2. Добавить  3. Найти  4. Статус")
        print("5. Удалить   6. Статистика  7. Сохранить  8. Выйти")
        choice = input("Команда: ").strip()

        if choice == "1":
            show_records(records)
        elif choice == "2":
            title = ask_str("Название: ")
            category = ask_str("Категория: ")
            amount = ask_int("Количество: ", minimum=0)
            add_record(records, title, category, amount)
            print("Добавлено")
        elif choice == "3":
            query = ask_str("Подстрока названия: ")
            found = find_records(records, query)
            if not found:
                print("Ничего не найдено")
            else:
                for record in found:
                    print(f'{record["id"]}. {record["title"]}')
        elif choice == "4":
            record_id = ask_int("ID: ", minimum=1)
            answer = input("Выполнено? (да/нет): ").strip().lower()
            if answer not in ("да", "нет"):
                print("Ответьте «да» или «нет»")
                continue
            if set_completed(records, record_id, answer == "да"):
                print("Статус обновлён")
            else:
                print("ID не найден")
        elif choice == "5":
            record_id = ask_int("ID: ", minimum=1)
            confirm = input("Удалить? (да/нет): ").strip().lower()
            if confirm == "да":
                print("Удалено" if delete_record(records, record_id) else "ID не найден")
            else:
                print("Отменено")
        elif choice == "6":
            stats = statistics(records)
            print(f'Всего: {stats["total"]}, выполнено: {stats["completed"]}, '
                  f'не выполнено: {stats["not_completed"]}, '
                  f'сумма: {stats["amount_sum"]}')
            for category, total in stats["by_category"].items():
                print(f"  {category}: {total}")
        elif choice == "7":
            try:
                save_records(data_path, records)
                print("Сохранено")
            except OSError as error:
                print(f"Ошибка сохранения: {error}")
        elif choice == "8":
            while True:
                answer = input("Сохранить перед выходом? (да/нет): ").strip().lower()
                if answer == "да":
                    try:
                        save_records(data_path, records)
                    except OSError as error:
                        print(f"Ошибка сохранения: {error}. Остаёмся в меню.")
                        break
                    return
                if answer == "нет":
                    return
                print("Ответьте «да» или «нет»")
        else:
            print("Неизвестная команда")


if __name__ == "__main__":
    main()
