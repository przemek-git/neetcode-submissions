class Solution:
    def isPalindrome(self, s: str) -> bool:
        clean = ''
        for c in s:
            if c.isalnum():
                clean += c.upper()
        return clean == clean[::-1]