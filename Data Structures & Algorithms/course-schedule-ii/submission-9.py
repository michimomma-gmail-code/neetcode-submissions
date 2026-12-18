class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        indegree = [0] * numCourses
        adj = defaultdict(list)
        for crs, pre in prerequisites:
            adj[pre].append(crs)
            indegree[crs] += 1
        
        que = deque( [i for i in range(numCourses) if indegree[i] == 0] )
        order = []
        while que:
            pre = que.popleft()
            order.append(pre)

            for crs in adj[pre]:
                indegree[crs] -= 1
                if indegree[crs] == 0:
                    que.append(crs)

        
        return order if len(order) == numCourses else []

