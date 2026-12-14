class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:

        temp = []
        inserted = False

        for interval in intervals:
            if not inserted and newInterval[0] < interval[0]:
                temp.append(newInterval)
                inserted = True
            temp.append(interval)
        
        if not inserted:
            temp.append(newInterval)

        
        res = [temp[0][:]]

        for start, end in temp[1:]:
            if start <= res[-1][1]:
                res[-1][1] = max(res[-1][1], end)
            else:
                res.append([start, end])

        return res

                