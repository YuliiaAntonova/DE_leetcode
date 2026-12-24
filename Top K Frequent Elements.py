import heapq
from typing import List, Counter


# class Solution:
#     def topKFrequent(self, nums: List[int], k: int) -> List[int]:
#         count = 0
#         listFrequent = []
#         un_frequent = Counter(nums)
#         print(un_frequent)
#         result = un_frequent.most_common(k)
#         for key, value in result:
#             listFrequent.append(key)
#         return listFrequent

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        c = Counter(nums)
        most_common = [key for key, val in c.most_common(k)]
        return most_common

nums = [1,2,2,3,3,3]
k = 2
res = Solution().topKFrequent(nums,k)
print(res)