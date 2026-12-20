class Solution:
    def isValid(self, s: str) -> bool:

        opposite = {")" : "(", "}" : "{", "]": "["}

        stack = []
        for char in s:
            if char in opposite:
                if not stack or stack.pop() != opposite[char]:
                    return False
            else:
                stack.append(char)

        return not stack