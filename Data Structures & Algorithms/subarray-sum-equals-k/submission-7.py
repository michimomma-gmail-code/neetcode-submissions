class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        # subarray sum: cum[i] - cum[i+j]
        # for i (cum[i]), target = k - cum[i]
        #   cum[1] = 1
        #   target = 2 - 1 = 1
        #   
        res = 0
        cums = {0: 1}
        running = 0
        for num in nums:
            running += num
            target = running - k
            if target in cums:
                res += cums[target]
            cums[running] = cums.get(running, 0) + 1
        
        return res


