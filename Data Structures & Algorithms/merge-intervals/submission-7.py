class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        temp = sorted(intervals)

        res = [ temp[0][:] ]
        for start, end in temp[1:]:
            if start <= res[-1][1]:
                res[-1][1] = max(res[-1][1], end)
            else:
                res.append([start, end])
        
        return res