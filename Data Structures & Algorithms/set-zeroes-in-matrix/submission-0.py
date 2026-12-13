class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        m = len(matrix)
        n = len(matrix[0])
        zeros = []
        for i in range(m):
            for j in range(n):
                if matrix[i][j] == 0:
                    zeros.append([i, j])

        for row, column in zeros:
            matrix[row] = [0] * len(matrix[row])
            for i in range(len(matrix)):
                matrix[i][column] = 0

        
        
        