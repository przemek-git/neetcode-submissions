class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        m = {
            ')' : '(',
            '}' : '{',
            ']' : '['
        }

        for c in s:
            if c in m and not stack:
                return False
            if c in m and stack:
                last = stack.pop()
                if last != m[c]:
                    return False 
            else:
                stack.append(c)

        return False if stack else True 