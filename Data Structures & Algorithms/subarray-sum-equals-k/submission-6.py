class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        res = 0
        cums = 0
        pre_cums = {0: 1}
        for num in nums:
            cums += num
            target = cums - k

            if target in pre_cums:
                res += pre_cums[target]
            
            pre_cums[cums] = 1 + pre_cums.get(cums, 0)

        print(pre_cums)

        return res