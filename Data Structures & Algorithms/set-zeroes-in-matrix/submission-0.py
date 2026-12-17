class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        
        rows = len(matrix)
        cols = len(matrix[0])

        setcols = set()
        setrows = set()

        for row in range(rows):
            for col in range(cols):
                if matrix[row][col] == 0:
                    setrows.add(row)
                    setcols.add(col)


        for row in setrows:
            for col in range(cols):
                matrix[row][col] = 0

        for col in setcols:
            for row in range(rows):
                matrix[row][col] = 0

