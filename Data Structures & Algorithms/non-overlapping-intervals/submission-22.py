class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort()

        # [1, 2] and [2, 3] non-overlapping
        # overlap: curr[0] < prev[1]
        prev_end = intervals[0][1]
        res = 0
        for i in range(1, len(intervals)):
            curr = intervals[i]

            if curr[0] < prev_end:
                # remove curr
                prev_end = min(prev_end, curr[1])
                res += 1
            else:
                prev_end = curr[1]

        return res

