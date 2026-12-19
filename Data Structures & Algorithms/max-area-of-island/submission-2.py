class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        
        d = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        m, n = len(grid), len(grid[0])

        def dfs(i, j):

            count = 1
            grid[i][j] = 0

            for di, dj in d:
                ni, nj = i + di, j + dj

                if (0 <= ni < m and 0 <= nj < n) and grid[ni][nj] == 1:
                    count += dfs(ni, nj)

            return count

        res = 0
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    res = max(res, dfs(i, j))

        return res    