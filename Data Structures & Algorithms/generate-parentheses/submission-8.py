class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []
        substring = []

        def dfs(num_open, num_close):
            if len(substring) == 2 * n:
                res.append("".join(substring))
                return

            if num_open < n:
                substring.append("(")
                dfs(num_open + 1, num_close)
                substring.pop()

            if num_open > num_close:
                substring.append(")")
                dfs(num_open, num_close + 1)
                substring.pop()

            return


        dfs(0, 0)
        print(res)

        return res
