class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals = sorted(intervals)
        print(intervals)

        res = []

        prev = intervals[0] 

        for i in range(1, len(intervals)):
            cur = intervals[i]
            if prev[1] >= cur[0]:
                # merge
                prev[1] = max(prev[1], cur[1])
            else:
                res.append(prev)
                prev = cur

        res.append(prev)

        return res