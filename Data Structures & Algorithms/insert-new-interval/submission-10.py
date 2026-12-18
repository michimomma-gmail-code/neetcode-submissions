class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        # [1, 3]     [4,  6]
        #    [2,    5]
        res = []
        n = len(intervals)

        l, r = 0, len(intervals) 
        target = newInterval[0]
        while l < r:
            mid = (r - l) // 2 + l
            if intervals[mid][1] < target:
                l = mid + 1
            else:
                r = mid

        res = intervals[:l]

        # i = 0
        # while i < n and intervals[i][1] < newInterval[0]:
        #     res.append(intervals[i])
        #     i += 1
        i = l
        # intervals[i][1] <= newInterval[0]
        while i < n and intervals[i][0] <= newInterval[1]:
            newInterval[0] = min(newInterval[0], intervals[i][0])
            newInterval[1] = max(newInterval[1], intervals[i][1])
            i += 1

        res.append(newInterval)

        while i < n:
            res.append(intervals[i])
            i += 1

        
        return res