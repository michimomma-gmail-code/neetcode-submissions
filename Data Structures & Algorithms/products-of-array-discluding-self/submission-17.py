class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        n = len(nums)
        for_cums = [0] * n
        bak_cums = [0] * n

        nz = sum([nums[i] == 0 for i in range(n)])
        print(nz)
        if nz >= 2:
            return [0] * n
        running = 1
        for i in range(n):
            running *= nums[i]
            for_cums[i] = running

        running = 1
        for i in range(n - 1 , -1, -1):
            running *= nums[i]
            bak_cums[i] = running # n - 1 - ()

        res = [0] * n
        for i in range(n):
            f = for_cums[i - 1] if i > 0 else 1
            b = bak_cums[i + 1] if i < n - 1 else 1

            res[i] = f * b
            #* bak_cums[i + 1]

        return res