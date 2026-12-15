class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        n = len(board)
        sudoku = {}

        for i in range(n):
            sudoku.clear()
            for j in range(n):
                val = board[i][j]

                if val == ".":
                    continue

                if val in sudoku:
                    return False

                sudoku[val] = 1

        for i in range(n):
            sudoku.clear()
            for j in range(n):
                val = board[j][i]

                if val == ".":
                    continue

                if val in sudoku:
                    return False

                sudoku[val] = 1

        for row in range(0, n, 3):
            for col in range(0, n, 3):
                sudoku.clear()
                for i in range(row, row+3):
                    for j in range(col, col+3):
                        val = board[j][i]

                        if val == ".":
                            continue

                        if val in sudoku:
                            return False

                        sudoku[val] = 1

                        
                        


        return True
