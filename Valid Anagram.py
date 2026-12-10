# Given two strings s and t, return true if the two strings are anagrams of each other, otherwise return false.
# Two strings are anagrams if they contain the same characters, with each character appearing the same number of times, regardless of order.
#
# Example 1:
# Input: s = "racecar", t = "carrace"
#
# Output: true

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # if len(s) != len(t):
        #     return False
        # return sorted(s) == sorted(t)
        if len(s) != len(t):
            return False
        countS, countT = {}, {}
        for i in range(len(s)):
            countS[s[i]] = countS.get(s[i], 0) + 1
            countT[t[i]] = countT.get(t[i], 0) + 1
        return countS == countT


res = Solution()
result = res.isAnagram("eat", "tea")
print(result)