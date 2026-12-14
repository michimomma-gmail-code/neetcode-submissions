class Solution:
    def search(self, nums: List[int], target: int) -> int:

        l, r = 0, len(nums)

        while l < r:
#            mid = (r + l) // 2
            mid = l + (r - l) // 2 

            if nums[mid] < target:
                l = mid + 1
            else:
                r = mid

        if l >= len(nums) or nums[l] != target:
            return -1

        return l
