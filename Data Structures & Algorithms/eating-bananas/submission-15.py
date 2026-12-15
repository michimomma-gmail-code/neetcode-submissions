class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        def verify(piles, h, k):
            if k == 0:
                return False
            tot = 0
            for p in piles:
                tot += - (-p // k)
#            print(f'tot = {tot}')
            if tot <= h:
                return True
            else:
                return False
        
        m = max(piles)
        # for p in piles:
        #     m = max(p, m)

        # l, u = 0, m
        # min_k = m
        # while l <= u and u > 0:
        #     mid = - (-(l + u) // 2)
        #     tmp = verify(piles, h, mid)
        #     if tmp:
        #         min_k = min(min_k, mid)
        #         u = mid -1
        #     else:
        #         l = mid +1

        l, u = 0, m
#        min_k = m
        while l < u:
            mid = (l + u) // 2
            tmp = verify(piles, h, mid)
            if tmp:
#                min_k = min(min_k, mid)
                u = mid 
            else:
                l = mid + 1

        return l


