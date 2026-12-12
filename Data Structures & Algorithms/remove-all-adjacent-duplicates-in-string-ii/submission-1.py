class Solution:
    def removeDuplicates(self, s: str, k: int) -> str:
        stack = []

        for char in s:
            # if not stack:
            #     stack.append(char)
            #     continue
            if stack and char == stack[-1][0]:
                stack[-1][1] += 1
            else:
                stack.append( [char, 1] )

            if stack[-1][1] == k:
                stack.pop()

        res = []
        for d in stack:
            res.append(d[0] * d[1])
        return "".join(res)
