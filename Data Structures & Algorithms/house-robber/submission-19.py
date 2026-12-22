class Solution:
    def rob(self, nums: List[int]) -> int:
        prev2 = 0
        prev1 = 0

        for num in nums:
            cur = max(prev1, prev2 + num)
            prev1, prev2 = cur, prev1

        return prev1
