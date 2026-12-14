"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        
        intervals = sorted(intervals, key = lambda i: i.start)
#        print([ (intervals[i].start, intervals[i].end) for i in range(len(intervals))] )

        minhash = []
        res = 0
        for i in range(len(intervals)):
            st, ed = intervals[i].start, intervals[i].end
            tm = st

            while minhash and minhash[0][0] <= st:
                heapq.heappop( minhash )

            heapq.heappush(minhash, (ed, i))
            res = max(res, len(minhash))

        return res