class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        # [[1, 2], [1, 4], [2, 4]]
        # keep min(prev_end, cur_end) as one is removed

        intervals.sort()
#        print(intervals)

        prev_end = intervals[0][1]
        res = 0
        for i in range(1, len(intervals)):
            cur = intervals[i]
            if prev_end > cur[0]: #overlap
                res += 1
                prev_end = min(prev_end, cur[1])
            else:
                prev_end = cur[1]

        return res