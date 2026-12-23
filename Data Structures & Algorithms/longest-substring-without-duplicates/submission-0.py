class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        longest = ""
        res = 0

        for i in range(len(s)):
            if s[i] not in longest:
                longest += s[i]
            else:
                res = max(res, len(longest))
        return res
