class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        m, n = len(matrix), len(matrix[0])

        zeros = [(i, j) for i in range(m)
                        for j in range(n) if matrix[i][j] == 0]

        for row, column in zeros:
            matrix[row] = [0] * n

            for i in range(m):
                matrix[i][column] = 0