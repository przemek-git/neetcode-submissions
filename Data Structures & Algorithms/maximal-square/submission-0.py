class Solution:
    def maximalSquare(self, matrix: List[List[str]]) -> int:
        ROWS = len(matrix)
        COLS = len(matrix[0])

        dt = [[0] * (COLS + 1) for _ in range(ROWS + 1)]
        max_dimension = 0

        for r in range(ROWS - 1, -1, -1):
            for c in range(COLS - 1, -1, -1):
                if matrix[r][c] == "1":
                    dt[r][c] = 1 + min(dt[r + 1][c], dt[r + 1][c + 1], dt[r][c + 1])
                    max_dimension = max(dt[r][c], max_dimension)

        return pow(max_dimension, 2)
