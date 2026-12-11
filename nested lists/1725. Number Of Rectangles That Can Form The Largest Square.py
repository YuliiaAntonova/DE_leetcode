# Example 1:
#
# Input: rectangles = [[5,8],[3,9],[5,12],[16,5]]
# Output: 3
# Explanation: The largest squares you can get from each rectangle are of lengths [5,3,5,5].
# The largest possible square is of length 5, and you can get it out of 3 rectangles.
# Example 2:
#
# Input: rectangles = [[2,3],[3,7],[4,3],[3,7]]
# Output: 3
from typing import List


class Solution:
    def countGoodRectangles(self, rectangles: List[List[int]]) -> int:
        count = 0
        max_size = 0
        for i, j in rectangles:
            side = min(i, j)
            if side > max_size:
                max_size = side
                count = 1
            elif side == max_size:
                count += 1
        return count




rectangles = [[5,8],[3,9],[5,12],[16,5]]
res = Solution().countGoodRectangles(rectangles)
print(res)

