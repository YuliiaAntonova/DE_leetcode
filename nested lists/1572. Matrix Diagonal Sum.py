# 1572. Matrix Diagonal Sum
# Easy
#
# Topics
# premium lock icon
# Companies
#
# Hint
# Given a square matrix mat, return the sum of the matrix diagonals.
#
# Only include the sum of all the elements on the primary diagonal and all the elements on the secondary diagonal that are not part of the primary diagonal.



class Solution:
    def diagonalSum(self, mat: list[list[int]]) -> int:
        height = len(mat)
        width = len(mat[0])

        sum_diagonal = 0

        for i in range(height):
            for j in range(width):
                if i == j:

                    sum_diagonal += mat[i][j]
                    if i != width -1 - j:
                      sum_diagonal += mat[i][width -1 - j]
        return sum_diagonal


mat = [[1,2,3],
      [4,5,6],
      [7,8,9]]

res = Solution().diagonalSum(mat)
print(res)
