class Solution:
    def isPalindrome(self, s: str) -> bool:
        if not str.isspace(s):
          formated_s = s.replace(" ", "").lower()
          l_abs = ''.join(filter(str.isalnum, formated_s))
        else:
            l_abs = s

        if l_abs == l_abs[::-1]:
            return True
        return False

# s = "race a car"
# s = " "
s = "."
# s = "Was it a car or a cat I saw?"
res = Solution().isPalindrome(s)
print(res)