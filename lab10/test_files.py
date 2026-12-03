import csv
from pathlib import Path
from tempfile import TemporaryDirectory
from files_lab import read_matrix, selected_sum, export_csv


def expect_value_error(text):
    with TemporaryDirectory() as directory:
        path = Path(directory) / "matrix.txt"
        path.write_text(text, encoding="utf-8")
        try:
            read_matrix(path)
        except ValueError:
            return
        else:
            assert False, f"Ожидался ValueError для {text!r}"


with TemporaryDirectory() as directory:
    path = Path(directory) / "matrix.txt"
    path.write_text("1 2\n7 -1\n", encoding="utf-8")
    assert read_matrix(path) == [[7, -1]]
    path.write_text("1 1\n0\n", encoding="utf-8")
    assert read_matrix(path) == [[0]]

expect_value_error("")
expect_value_error("0 3\n")
expect_value_error("1 2\n1\n")
expect_value_error("1 2\n1 x\n")
expect_value_error("1 1\n0\n0\n")

assert selected_sum([[1, -2, 3], [4, 0, -6]]) == -3
assert selected_sum([]) == 0

# доп: экспорт CSV стандартным модулем
with TemporaryDirectory() as directory:
    path = Path(directory) / "out.csv"
    export_csv([[1, -2, 3], [4, 0, -6]], path)
    with open(path, encoding="utf-8", newline="") as file:
        rows = list(csv.reader(file))
    assert rows == [["1", "-2", "3"], ["4", "0", "-6"]]
    # пустая матрица — пустой файл
    empty = Path(directory) / "empty.csv"
    export_csv([], empty)
    assert empty.read_text(encoding="utf-8") == ""

print("Все проверки работы 10 пройдены")
