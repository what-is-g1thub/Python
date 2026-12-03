from table import row_sums, column_sums, diagonal_pattern, transform

assert row_sums([[1, 2, 3], [4, 5, 6]]) == [6, 15]
assert column_sums([[1, 2, 3], [4, 5, 6]]) == [5, 7, 9]
assert row_sums([]) == [] and column_sums([]) == []
assert row_sums([[7]]) == [7] and column_sums([[7]]) == [7]
assert diagonal_pattern(1) == [[0]]
assert diagonal_pattern(3) == [[0, 1, 1], [2, 0, 1], [2, 2, 0]]
assert row_sums([[1], [-1], [0]]) == [1, -1, 0]
assert column_sums([[1], [-1], [0]]) == [0]

control = [[-2, 0, 3], [4, -5, 6]]
assert transform(control) == [[-1, 0, 3], [2, -5, 3]]
assert transform([]) == []

result = transform(control)
result[0][0] = 999
assert control[0][0] == -2, "исходная матрица не должна меняться"

print("Все проверки работы 9 пройдены")
