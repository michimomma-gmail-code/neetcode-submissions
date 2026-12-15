class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals = sorted(intervals).copy()

        prev_end = intervals[0][1]

        print(intervals)

        remove = 0

        for i in range(1, len(intervals)):
            cur = intervals[i]

            if prev_end > cur[0]:
                remove += 1
                prev_end = min(prev_end, cur[1])
            else:
                prev_end = cur[1]

        return remove