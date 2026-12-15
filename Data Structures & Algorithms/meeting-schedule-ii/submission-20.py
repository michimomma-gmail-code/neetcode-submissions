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
            st, ed = intvl.start, intvl.end

            while minheap and st >= minheap[0]:
                heapq.heappop(minheap)

            heapq.heappush(minheap, ed)

            res = max(res, len(minheap))

        return res