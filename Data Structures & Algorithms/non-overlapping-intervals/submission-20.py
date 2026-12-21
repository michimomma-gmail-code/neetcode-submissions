class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort()

        prev_end = intervals[0][1]
        res = 0
        for i in range(1, len(intervals)):
            cur = intervals[i]

            if cur[0] < prev_end:
                # overlap
                prev_end = min(prev_end, cur[1])
                res += 1
            else:
                prev_end = cur[1]
        

        return res
