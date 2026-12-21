"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        # sort w.r.t. start time
        # start meeting 
        # put in the heap (first end time) pop if meeting ends

        intervals = sorted(intervals, key = lambda x: x.start)
        res = 0
        minheap = []
        for intvl in intervals:
            st, ed = intvl.start, intvl.end
#            print(st, ed)
            while minheap and minheap[0] <= st:
                heapq.heappop(minheap)
            
            heapq.heappush(minheap, ed)
            res = max(res, len(minheap))
#            print(len(minheap))
        return res
