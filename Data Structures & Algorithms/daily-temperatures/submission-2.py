class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        res = [0] * len(temperatures)

        for i, temp in enumerate(temperatures):
            if stack and stack[-1][0] < temp:
                while stack and stack[-1][0] < temp:
                    _, j = stack.pop()
                    res[j] = i - j
            stack.append( [temp, i] )


        return res