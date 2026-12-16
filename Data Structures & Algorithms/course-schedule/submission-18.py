class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        numPre = [0] * numCourses
        graph = defaultdict(list) # pre -> [crs]

        for crs, pre in prerequisites:
            numPre[crs] += 1
            graph[pre].append(crs)
        
        que = deque([crs for crs, cnt in enumerate(numPre) if cnt == 0 ])
        taken = 0
        while que:
            pre = que.popleft()
            taken += 1
            for crs in graph[pre]:
                numPre[crs] -= 1
                if numPre[crs] == 0:
                    que.append(crs)

        return taken == numCourses