class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals = sorted(intervals).copy()

        prev = intervals[0]

        print(intervals)

        remove = 0

        for i in range(1, len(intervals)):
            cur = intervals[i]

            if prev[1] > cur[0]:
                remove += 1
                prev[1] = min(prev[1], cur[1])
            else:
                prev = cur

        return remove