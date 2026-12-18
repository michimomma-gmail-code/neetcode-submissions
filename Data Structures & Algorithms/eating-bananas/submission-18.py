class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        
        def feasible(r):
            val = 0
            for p in piles:
                val += (p + (r - 1)) // r
            return val <= h

        l, r = 1, max(piles)

        while l < r:
            mid = (r - l) // 2 + l
            if feasible(mid):
                r = mid
            else:
                l = mid + 1
            
        return l

        