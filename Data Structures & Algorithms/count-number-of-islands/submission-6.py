class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        
        seen = set()
        m, n = len(grid), len(grid[0])

        d = [(0, 1), (0, -1), (1, 0), (-1, 0)]

        def dfs(i, j):
            if not ( (0 <= i < m) and (0 <= j < n) ):
                return False
            
            if (i, j) in seen:
                return False
            seen.add((i, j))

            if grid[i][j] == "0":
                return False

            for di, dj in d:
                nxt_i, nxt_j = i + di, j + dj
                dfs(nxt_i, nxt_j)

            return True

        res = 0
        for i in range(m):
            for j in range(n):
                if (i, j) not in seen and grid[i][j] == "1":
                    res += 1
                    dfs(i, j)

        
        return res

        