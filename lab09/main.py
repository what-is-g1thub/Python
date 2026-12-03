from table import row_sums, column_sums, diagonal_pattern, transform


def read_matrix():
    rows = int(input("Количество строк: "))
    columns = int(input("Количество столбцов: "))
    matrix = []
    for _ in range(rows):
        row = [int(part) for part in input("Строка таблицы: ").split()]
        while len(row) != columns:
            print(f"Нужно ровно {columns} чисел")
            row = [int(part) for part in input("Повторите строку: ").split()]
        matrix.append(row)
    return matrix


def read_size():
    """Положительный целый размер узора с повторным вводом."""
    while True:
        text = input("Размер узора (>= 1): ").strip()
        try:
            size = int(text)
        except ValueError:
            print("Нужно целое число")
            continue
        if size < 1:
            print("Размер должен быть >= 1")
            continue
        return size


def main():
    matrix = read_matrix()
    print("Суммы строк:", row_sums(matrix))
    print("Суммы столбцов:", column_sums(matrix))
    size = read_size()
    for row in diagonal_pattern(size):
        print(*row)
    print("Исходная:", matrix)
    print("Вариант 11:", transform(matrix))


if __name__ == "__main__":
    main()
