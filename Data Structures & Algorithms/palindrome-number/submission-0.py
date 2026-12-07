class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x < 0:
            return False
        if x < 10:
            return True

        stack = []
        temp = x
        while temp > 0:
            stack.append(temp % 10)
            temp //= 10

        return stack == stack[::-1]