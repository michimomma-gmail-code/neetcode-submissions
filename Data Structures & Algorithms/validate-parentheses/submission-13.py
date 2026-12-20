class Solution:
    def isValid(self, s: str) -> bool:

        opposite = {")" : "(", "}" : "{", "]": "["}

        stack = []
        for char in s:
            if stack and stack[-1] == opposite.get(char):
                stack.pop()
            else:
                stack.append(char)

        return stack == []