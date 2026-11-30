def sort_matrix_by_ascending_row_sum(matrix: list[list[int]]) -> list[list[int]]:
    return sorted(matrix, key=lambda row: sum(row))
