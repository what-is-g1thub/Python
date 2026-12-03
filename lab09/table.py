def row_sums(matrix):
    return [sum(row) for row in matrix]


def column_sums(matrix):
    if not matrix:
        return []
    columns = len(matrix[0])
    return [sum(row[column] for row in matrix) for column in range(columns)]


def diagonal_pattern(size):
    """0 на диагонали, 1 выше, 2 ниже."""
    matrix = []
    for row in range(size):
        line = []
        for column in range(size):
            if row == column:
                line.append(0)
            elif row < column:
                line.append(1)
            else:
                line.append(2)
        matrix.append(line)
    return matrix


def transform(matrix):
    """Вариант 11: чётные разделить на 2 целочисленно."""
    result = []
    for row in matrix:
        new_row = []
        for value in row:
            if value % 2 == 0:
                new_row.append(value // 2)
            else:
                new_row.append(value)
        result.append(new_row)
    return result
