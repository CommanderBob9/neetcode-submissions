class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for n in tokens:
            if n not in "+-*/":
                stack.append(int(n))
                continue

            a = int(stack[-2])
            b = int(stack[-1])

            if n == "+":
                result = a + b
            elif n == "-":
                result = a - b
            elif n == "*":
                result = a * b
            elif n == "/":
                result = int(a / b)
            
            stack.pop()
            stack.pop()
            stack.append(result)
        return stack[0]