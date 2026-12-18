"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        intervals = sorted(intervals, key = lambda x: x.start)
        minheap = []
        res = 0
        for intvl in intervals:

            while minheap and minheap[0] <= intvl.start:
                heapq.heappop(minheap)
            
            heapq.heappush(minheap, intvl.end)
            res = max(res, len(minheap))

        return res