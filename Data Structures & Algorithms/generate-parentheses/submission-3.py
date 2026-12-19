class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        
        res = []
        substring = []
        def dfs(nopen, nclose):
            if len(substring) == 2 * n:
                res.append("".join(substring))
                return

            if nopen < n:
                substring.append("(")
                dfs(nopen + 1, nclose)
                substring.pop()

            if nclose < nopen:
                substring.append(")")
                dfs(nopen, nclose + 1)
                substring.pop()
    
        dfs(0, 0)

        return res