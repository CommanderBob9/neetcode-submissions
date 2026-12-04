class Solution:
    def isValid(self, s: str) -> bool:
        close = {")": "(", "}": "{", "]": "["}
        stack = []
        if len(s) % 2 == 1:
            return False
        for c in s:
            if c in close:
                if stack and stack[-1] == close[c]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(c)
        return len(stack) == 0
            