# Input:
# nums = [3,4,5,6], target = 7
from typing import List

Output: [0,1]


class Solution:
    def twoSum(self, nums, target):

        lookup = {}
        for cnt, num in enumerate(nums, start=1): # or without start
            # print(cnt, num)
            if target - num in lookup:
                # print(lookup[target - num], lookup)
                return [lookup[target - num], cnt]
            lookup[num] = cnt


nums = [1,2,3,4]
target = 3
# nums=[5,5]
# target=10
# nums=[1,3,4,2]
# target=6
res = Solution().twoSum(nums, target)
print(res)
# nums = [3, 4, 5, 6]