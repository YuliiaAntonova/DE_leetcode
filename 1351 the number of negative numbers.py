# Example 1:
#
# Input: grid = [[4,3,2,-1],[3,2,1,-1],[1,1,-1,-2],[-1,-1,-2,-3]]
# Output: 8
# Explanation: There are 8 negatives number in the matrix.
# Example 2:
#
# Input: grid = [[3,2],[1,0]]
# Output: 0
from matplotlib.pyplot import grid

# O(m*n)
class Solution:
    def countNegatives(self, grid: list[list[int]]) -> int:
        negative_count = 0
        for i in range(len(grid)):
            for j in range(len(grid[i])):
                if grid[i][j] < 0:
                    negative_count += 1
        return negative_count


grid = [[3,2],[1,0]]
res = Solution().countNegatives(grid)
print(res)
# O(1)
#
# class Solution:
#     def countNegatives(self, grid: List[List[int]]) -> int:
#         count = 0
#         cols = len(grid[0])
#
#         for row in grid:
#             left, right = 0, cols - 1
#             first_neg = cols  # default if no negative found
#
#             while left <= right:
#                 mid = (left + right) // 2
#                 if row[mid] < 0:
#                     first_neg = mid
#                     right = mid - 1
#                 else:
#                     left = mid + 1
#
#             count += cols - first_neg
#
#         return count

