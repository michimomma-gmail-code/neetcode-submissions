class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        n = len(isConnected)
        parent = [i for i in range(n)]
        rank = [1 for _ in range(n)]

        def find(i):
            while parent[i] != i:
                parent[parent[i]] = parent[i]
                i = parent[i]

            return parent[i]

        def union(i, j):
            pi, pj = find(i), find(j)
            if pi == pj:
                return False

            if rank[pi] < rank[pj]:
                parent[pi] = pj
            else:
                parent[pj] = pi

            return True

        res = n
        for i in range(n):
            for j in range(i + 1, n):
                if isConnected[i][j] == 1:
                    if union(i, j):
                        res -= 1
        
        return res
