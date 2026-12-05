class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []

        operands = ('+', '-', '*', '/')
        
        for t in tokens:
            if t in operands:

                second = stack.pop()
                first = stack.pop()
                if t == '+':
                    stack.append(first + second)
                elif t == '-':
                    stack.append(first - second)                    
                elif t == '*':
                    stack.append(first * second)
                else:
                    stack.append(int(first / second))
            else:
                stack.append(int(t))

        return stack.pop()