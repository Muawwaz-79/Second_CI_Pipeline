"""Program 39: Transpose a Matrix."""


def transpose_matrix(matrix: list) -> list:
    """Return the transpose of a matrix (rows become columns)."""
    if not matrix:
        return []
    return [list(row) for row in zip(*matrix)]


if __name__ == "__main__":
    rows = int(input("Enter number of rows: "))
    matrix = []
    for _ in range(rows):
        matrix.append(list(map(int, input("Enter row (space separated): ").split())))
    print("Transposed matrix:")
    for row in transpose_matrix(matrix):
        print(row)
