class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums)

        while l < r:

            mid = (r - l) // 2 + l
            if nums[mid] == target:
                return mid
                
            if nums[l] <= nums[mid]:
                if nums[mid] >= target >= nums[l]:
                    r = mid
                else:
                    l = mid + 1
            else:
                if nums[mid] < target <= nums[r-1]:
                    l = mid + 1
                else:
                    r = mid

        return l if l < len(nums) and nums[l] == target else -1