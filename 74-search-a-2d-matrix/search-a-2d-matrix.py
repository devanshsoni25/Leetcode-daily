class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        rows = len(matrix)
        cols = len(matrix[0])
        colu = cols - 1

        i = 0
        j = rows - 1

        while i <= j:
            mid = (i + j) // 2

            if matrix[mid][colu] == target:
                return True

            elif matrix[mid][colu] < target:
                i = mid + 1

            elif matrix[mid][0] > target:
                j = mid - 1

            else:
                break

        if i > j:
            return False

        low = 0
        high = cols - 1

        while low <= high:
            midu = (low + high) // 2

            if matrix[mid][midu] == target:
                return True

            elif matrix[mid][midu] > target:
                high = midu - 1

            else:
                low = midu + 1

        return False