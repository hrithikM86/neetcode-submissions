class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rows = len(matrix)
        cols = len(matrix[0])

        left = 1
        right = rows*cols

        while left <= right:
            mid = (left+right)//2

            if mid % cols == 0:
                row = mid//cols
                col = cols
            else:
                row = mid//cols + 1
                col = mid % cols

            if target == matrix[row-1][col-1]:
                return True

            elif target <= matrix[row-1][col-1]:
                right = mid - 1

            else:
                left = mid + 1

        return False






        