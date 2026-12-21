class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        # [1, 3] [4, 6]
        #     [2, 5]
        # insert position: interval[1] < newInterval[0]
        # overlap: newInterval[1] <= intervals[0]  
        res = []

        n = len(intervals)
        i = 0
        while i < n and intervals[i][1] < newInterval[0]:
            res.append(intervals[i])
            i += 1

#        print("i = ", i)
        # newInterval[0] <= interval[i][0]
        while i < n and newInterval[1] >= intervals[i][0]:
            newInterval[0] = min(intervals[i][0], newInterval[0])
            newInterval[1] = max(intervals[i][1], newInterval[1])
            i += 1
        
        res.append(newInterval)

        if i < n:
            res.extend(intervals[i:])

        return res