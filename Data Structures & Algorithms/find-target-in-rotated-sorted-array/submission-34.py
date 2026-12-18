class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums) -1

        while l < r:
            mid = (r - l) // 2 + l

            if nums[mid] < nums[r]:
                if nums[mid] < target <= nums[r]:
                    l = mid + 1
                else:
                    r = mid
            else: # nums[mid] >= nums[r]
                if nums[l] <= target <= nums[mid]:
                    r = mid
                else:
                    l = mid + 1
        return l if l < len(nums) and nums[l] == target else -1