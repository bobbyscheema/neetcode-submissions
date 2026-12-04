class Solution:
    def isPalindrome(self, s: str) -> bool:
        rev_s = ""
        new_s = ""
        for c in s[::-1]:
            if c.isalnum():
                rev_s += c.lower()
    
        for c in s:
            if c.isalnum():
                new_s += c.lower()

        return rev_s == new_s
            