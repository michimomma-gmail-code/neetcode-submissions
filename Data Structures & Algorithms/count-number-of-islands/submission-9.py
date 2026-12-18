class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        
        m, n = len(grid), len(grid[0])

        d = [(0, 1), (0, -1), (1, 0), (-1, 0)]

        def dfs(i, j):
            if not (0 <= i < m and 0 <= j < n):
                return

            grid[i][j] = "0"

            for di, dj in d:
                ni, nj = i + di, j + dj
                if (0 <= ni < m and 0 <= nj < n) and grid[ni][nj] == "1":
                    dfs(ni, nj)

            return

        res = 0
        for i in range(m):
            for j in range(n):
                if grid[i][j] == "1":
                    res += 1
                    dfs(i, j)

        return res

            
