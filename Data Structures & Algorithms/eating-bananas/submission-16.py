class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        
        # minimax

        def valid(x):
            #ceiling of pile / x
            total = 0
            for p in piles:
                total += (p + (x - 1)) // x
            if total <= h:
                return True

        # need ceil -> bisect right

        l, r = 1, max(piles)

        while l < r:
            mid = (r - l) // 2 + l

            if valid(mid):
                r = mid
            else:
                l = mid + 1
            
        return l
        

        
