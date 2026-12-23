class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        running = 0
        res = nums[0]
        for num in nums:
            running = max(running + num, num)
            res = max(res, running)

        return res