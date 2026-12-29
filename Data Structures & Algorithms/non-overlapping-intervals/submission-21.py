class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort()

        # [1, 2] and [2, 3] non-overlapping
        # overlap: curr[0] < prev[1]
        prev = intervals[0]
        res = 0
        for i in range(1, len(intervals)):
            curr = intervals[i]

            if curr[0] < prev[1]:
                # remove curr
                prev[1] = min(prev[1], curr[1])
                res += 1
            else:
                prev = curr

        return res

