class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        cols = len(matrix)
        rows = len(matrix[0])

        for row in range(rows):
            for col in range(row + 1, cols):
                matrix[row][col], matrix[col][row] = matrix[col][row], matrix[row][col]

        for row in matrix:
            row.reverse()

