class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        l = 0
        rows = len(matrix)
        cols = len(matrix[0])
        r = rows * cols - 1
        
        while l <= r:
            mid = (l + r) // 2
            col = mid % cols
            row = mid // cols
            item = matrix[row][col]

            if item == target:
                return True
            elif item > target:
                r = mid - 1
            else: 
                l = mid + 1

        return False 

