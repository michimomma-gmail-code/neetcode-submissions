class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        
        subset = []
        res = []

        def dfs(i):
            res.append(subset.copy())

            for j in range(i, len(nums)):
                subset.append(nums[j])
                dfs(j + 1)
                subset.pop()

            return
            
        dfs(0)

        return res
            
