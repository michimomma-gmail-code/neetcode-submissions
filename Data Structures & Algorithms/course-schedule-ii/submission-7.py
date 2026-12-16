class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        graph = defaultdict(list)
        indegree = [0] * numCourses

        for c, p in prerequisites:
            graph[p].append(c) # pre -> crs
            indegree[c] += 1
        
        print(indegree)
        que = deque( [ c for c, deg in enumerate(indegree) if deg == 0] )

        order = []
        while que:
            crs = que.popleft()
            # take course
            order.append(crs)
            for nxt in graph[crs]:
                indegree[nxt] -= 1 
                if indegree[nxt] == 0:
                    que.append(nxt)


        return order if len(order) == numCourses else []