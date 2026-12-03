from pathlib import Path
from table import row_sums, column_sums
from files_lab import read_matrix, selected_sum, export_csv


def read_positive_integer():
    while True:
        text = input("Положительное целое: ").strip()
        try:
            value = int(text)
        except ValueError:
            print("Не целое число")
            continue
        if value <= 0:
            print("Должно быть больше нуля")
            continue
        return value


def main():
    folder = Path(__file__).resolve().parent
    source = folder / "matrix.txt"
    report = folder / "report.txt"
    csv_path = folder / "matrix_export.csv"

    try:
        matrix = read_matrix(source)
        rows = row_sums(matrix)
        columns = column_sums(matrix)
        variant = selected_sum(matrix)
    except FileNotFoundError:
        print(f"Файл не найден: {source}")
        return
    except UnicodeError:
        print("Ошибка кодировки входного файла")
        return
    except ValueError as error:
        print(f"Ошибка формата: {error}")
        return
    except OSError as error:
        print(f"Ошибка доступа: {error}")
        return

    try:
        with open(report, "w", encoding="utf-8") as file:
            file.write("Суммы строк: " + " ".join(map(str, rows)) + "\n")
            file.write("Суммы столбцов: " + " ".join(map(str, columns)) + "\n")
            file.write(f"Результат варианта: {variant}\n")
    except OSError as error:
        print(f"Ошибка записи отчёта: {error}")
        return
    print("Отчёт сохранён:", report)

    try:
        export_csv(matrix, csv_path)
        print("CSV сохранён:", csv_path)
    except OSError as error:
        print(f"Ошибка записи CSV: {error}")


if __name__ == "__main__":
    main()
