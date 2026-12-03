import csv


def read_matrix(path):
    with open(path, "r", encoding="utf-8") as file:
        lines = file.read().splitlines()

    while lines and lines[-1] == "":
        lines.pop()

    if not lines:
        raise ValueError("Файл пуст")

    header = lines[0].split()
    if len(header) != 2:
        raise ValueError("Строка 1: ожидалось 2 числа (строки и столбцы)")
    try:
        rows, columns = int(header[0]), int(header[1])
    except ValueError:
        raise ValueError("Строка 1: размеры должны быть целыми")
    if rows <= 0 or columns <= 0:
        raise ValueError("Строка 1: размеры должны быть положительными")

    data_lines = lines[1:]
    if len(data_lines) != rows:
        raise ValueError(f"Ожидалось {rows} строк данных, получено {len(data_lines)}")

    matrix = []
    for index, line in enumerate(data_lines, start=2):
        parts = line.split()
        if len(parts) != columns:
            raise ValueError(f"Строка {index}: ожидалось {columns} чисел")
        try:
            row = [int(part) for part in parts]
        except ValueError:
            raise ValueError(f"Строка {index}: нечисловая ячейка")
        matrix.append(row)
    return matrix


def selected_sum(matrix):
    """Вариант 11: сумма элементов последнего столбца (0 если пусто)."""
    if not matrix:
        return 0
    last = len(matrix[0]) - 1
    return sum(row[last] for row in matrix)


def export_csv(matrix, path):
    """Дополнительно: экспорт таблицы в CSV стандартным модулем csv."""
    with open(path, "w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        for row in matrix:
            writer.writerow(row)
