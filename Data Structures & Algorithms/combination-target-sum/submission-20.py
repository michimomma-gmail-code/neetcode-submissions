class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        substr = []
        subtotal = 0
        
        def dfs(i):
            nonlocal subtotal

            if subtotal == target:
                res.append(substr.copy())
                return
            
            for j in range(i, len(nums)):
                substr.append(nums[j])
                subtotal += nums[j]
                if subtotal <= target:
                    dfs(j)
                substr.pop()
                subtotal -= nums[j]


        dfs(0)

        return res