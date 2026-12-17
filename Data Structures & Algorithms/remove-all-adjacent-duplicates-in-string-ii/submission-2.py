class Solution:
    def removeDuplicates(self, s: str, k: int) -> str:
        stack = []
        # stak[i][[char, freq]]

        for char in s:

            if stack and stack[-1][0] == char:
                stack[-1][1] += 1

            else:
                stack.append( [char, 1] )

            while stack and stack[-1][1] == k:
                stack.pop()

        print(stack)
        return "".join([stc[0] * stc[1] for stc in stack ])