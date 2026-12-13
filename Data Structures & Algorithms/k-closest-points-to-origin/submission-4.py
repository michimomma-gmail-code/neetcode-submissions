class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        
        maxheap = []

        for x, y in points:
            d = x ** 2 + y ** 2
            if len(maxheap) < k:
                heapq.heappush(maxheap, (-d, x, y) )
            else:
                if d < -maxheap[0][0]:
                    heapq.heappushpop(maxheap, (-d, x, y))
        
        res = [[q[1], q[2]] for q in  maxheap]

        return res

