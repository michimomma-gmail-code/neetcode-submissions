class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        
        res = []
        subset = []
        subtotal = 0

        def dfs(i):
            nonlocal subtotal
            if subtotal > target:
                return

            if subtotal == target:
#                print("done", subset)
                res.append(subset.copy())
            
            if i == len(nums):
                return

            for j in range(i, len(nums)):
                subset.append(nums[j])
                subtotal += nums[j]
                dfs(j)
                subset.pop()
                subtotal -= nums[j]

        dfs(0)
        return res