class Solution:
    def removeDuplicates(self, s: str, k: int) -> str:
        stack = []

        for char in s:
            # if not stack:
            #     stack.append(char)
            #     continue
            if stack and char in stack[-1]:
                stack[-1][char] += 1
            else:
                stack.append({char: 1})

            if stack[-1][char] == k:
                stack.pop()

        res = []
        for d in stack:
            for char, count in d.items():
                res.append(char * count)
        return "".join(res)
