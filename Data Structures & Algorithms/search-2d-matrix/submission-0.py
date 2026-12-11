class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:

        y = len(matrix)
        x = len(matrix[0])

        # Find the correct row
        top = 0
        bottom = y - 1

        while top <= bottom:
            mid = top + (bottom - top) // 2

            if target < matrix[mid][0]:
                bottom = mid - 1

            elif target > matrix[mid][-1]:
                top = mid + 1

            else:
                # Target must be in this row
                row = matrix[mid]
                break
        else:
            return False

        # Binary search within the row
        left = 0
        right = x - 1

        while left <= right:
            mid = left + (right - left) // 2

            if row[mid] == target:
                return True
            elif row[mid] < target:
                left = mid + 1
            else:
                right = mid - 1

        return False