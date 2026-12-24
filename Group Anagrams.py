from itertools import groupby
from typing import List


class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # Source - https://stackoverflow.com/a/8181810
        # Posted by David Webb, modified by community. See post 'Timeline' for change history
        # Retrieved 2026-12-20, License - CC BY-SA 3.0

        output = [list(group) for key, group in groupby(sorted(strs, key=sorted), sorted)]
        return output

strs = ["act","pots","tops","cat","stop","hat"]
res = Solution()
result = res.groupAnagrams(strs)
print(result)
