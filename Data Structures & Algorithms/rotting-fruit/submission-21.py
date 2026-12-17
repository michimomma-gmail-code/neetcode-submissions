class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:

        m, n = len(grid), len(grid[0])

        d = [(0, 1), (0, -1), (1, 0), (-1, 0)]

        que = deque()
        fresh = 0
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    fresh += 1
                elif grid[i][j] == 2:
                    que.append((i, j))

        seen = set()
        minutes = 0

        while que and fresh > 0:
            minutes += 1

            for _ in range(len(que)):
                i, j = que.popleft()
                for di, dj in d:
                    nxt_i, nxt_j = i + di, j + dj
                    if not (0 <= nxt_i < m and 0 <= nxt_j < n):
                        continue

                    if grid[nxt_i][nxt_j] == 1:
                        que.append( (nxt_i, nxt_j) )
                        grid[nxt_i][nxt_j] = 0
                        fresh -= 1

        return minutes if fresh == 0 else -1


