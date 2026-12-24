# Input: nums = [1,7,3,6,5,6]
#
# Output: 3
from typing import List


class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
        total = sum(nums)
        # total = left + nums[i] + right
        print(total)
        lefttotalsum =0
        for i in range(len(nums)):
            rightsum = total - nums[i]- lefttotalsum
            print(rightsum)
            if lefttotalsum == rightsum:
                return i
            lefttotalsum += nums[i]
        return -1





nums = [1, 7, 3, 6, 5, 6]
result = Solution().pivotIndex(nums)
print(result)