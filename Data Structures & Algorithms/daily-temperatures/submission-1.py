class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        res = [0] * len(temperatures)
        for i, t in enumerate(temperatures):
            # stack[-1]: [i, t]
            while stack and stack[-1][1] < t:
                idx = stack[-1][0]
                res[idx] = i - idx
                stack.pop()
            
            stack.append((i, t))

        return res