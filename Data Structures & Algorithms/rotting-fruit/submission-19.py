class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:

        m, n = len(grid), len(grid[0])

        d = [(0, 1), (0, -1), (1, 0), (-1, 0)]

        que = deque()
        total_1 = 0
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    total_1 += 1
                elif grid[i][j] == 2:
                    que.append((i, j))

        if total_1 == 0:
            return 0

        seen = set()
        count = 0

        while que:
            count += 1
            num_itr = len(que)

            for _ in range(num_itr):
                (i, j) = que.popleft()
                for di, dj in d:
                    nxt_i, nxt_j = i + di, j + dj
                    if not (0 <= nxt_i < m and 0 <= nxt_j < n):
                        continue
                    if (nxt_i, nxt_j) in seen:
                        continue

                    if grid[nxt_i][nxt_j] == 1:
                        que.append( (nxt_i, nxt_j) )
                        seen.add((nxt_i, nxt_j))

        return (count - 1) if len(seen) == total_1 else -1


