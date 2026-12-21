class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        
        que = deque()
        m, n = len(grid), len(grid[0])
        num_one = 0
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 2:
                    que.append((i, j))
                elif grid[i][j] == 1:
                    num_one += 1

        d = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        minutes = 0
        while que and num_one > 0:
            minutes += 1
            for _ in range(len(que)):
                i, j = que.popleft()

                for di, dj in d:
                    ni, nj = i + di, j + dj

                    if (0 <= ni < m and 0 <= nj < n) and grid[ni][nj] == 1:
                        grid[ni][nj] = 2
                        num_one -= 1
                        que.append((ni, nj))

        return minutes if num_one == 0 else -1