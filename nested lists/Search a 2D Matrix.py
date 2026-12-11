# https://neetcode.io/problems/search-2d-matrix/question
from typing import List


class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        for i in range(len(matrix)):
            for j in range(len(matrix[0])):
                if matrix[i][j] == target:
                    return True
            return False


res = Solution()
result = res.searchMatrix([[1,3,5,7],[10,11,16,20],[23,30,34,60]],3)
print(result)