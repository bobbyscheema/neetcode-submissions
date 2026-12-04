class Solution:
    def isPalindrome(self, s: str) -> bool:
        rev_s = ''.join(c for c in s[::-1] if c.isalnum())
        new_s = ''.join(c for c in s if c.isalnum())

        return rev_s.lower() == new_s.lower()
            