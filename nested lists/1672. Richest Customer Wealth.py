# Input: accounts = [[1,2,3],[3,2,1]]
# Output: 6
# Explanation:
# 1st customer has wealth = 1 + 2 + 3 = 6
# 2nd customer has wealth = 3 + 2 + 1 = 6
# Both customers are considered the richest with a wealth of 6 each, so return 6.

class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        maxWealth = 0

        for i in accounts:
            if maxWealth < sum(i):
                maxWealth = sum(i)
        return maxWealth

    # def maximumWealth(self, accounts: list[list[int]]) -> int:
    #     maxWealth = 0
    #     for i in accounts:
    #         maxWealth = max(maxWealth, sum(i))
    #
    #     return maxWealth


res = Solution()
r = res.maximumWealth([[1,5],[7,3],[3,5]])
print(r)

