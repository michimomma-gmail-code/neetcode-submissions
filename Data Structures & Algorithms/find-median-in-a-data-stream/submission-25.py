class MedianFinder:

    def __init__(self):
        self.hi_minheap = []
        self.lo_maxheap = []

    def addNum(self, num: int) -> None:
        heapq.heappush(self.lo_maxheap, -num)
        heapq.heappush(self.hi_minheap, -heapq.heappop(self.lo_maxheap))
        while len(self.hi_minheap) > len(self.lo_maxheap):
            heapq.heappush(self.lo_maxheap, -heapq.heappop(self.hi_minheap))

    def findMedian(self) -> float:
        
        if len(self.lo_maxheap) > len(self.hi_minheap):
            return - self.lo_maxheap[0]
        else:
            return (self.hi_minheap[0] - self.lo_maxheap[0])/2.0