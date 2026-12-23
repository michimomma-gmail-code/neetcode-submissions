"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        # (0, 8) (8, 10) - not conflict
        # sort wrt start. 
        # end time in minheap
        # clean up heap while running through the intervals (at start time, remove ended ones)
        # cur_start < minheap[0]
        intervals = sorted(intervals, key = lambda x: x.start)
        res = 0
        minheap = []
        for intvl in intervals:
            st, ed = intvl.start, intvl.end

            while minheap and minheap[0] <= st:
                heapq.heappop(minheap)
            
            # minheap[0] > st
            heapq.heappush(minheap, ed)
            res = max(res, len(minheap))

        return res

