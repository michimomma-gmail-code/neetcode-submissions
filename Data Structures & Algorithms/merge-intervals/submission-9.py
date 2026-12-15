class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort()

#        prev = intervals[0]
        res = [intervals[0][:]]

        for i in range(1, len(intervals)):

            cur = intervals[i]

            if res[-1][1] >= cur[0]:
                # merge
                res[-1][1] = max(res[-1][1], cur[1])
            else:
                # save
                res.append(cur[:])
        
        return res