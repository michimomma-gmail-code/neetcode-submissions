class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums = sorted(nums)
        # c = nums[i] + nums[l] + nums[r]
        # c >= 3 * nums[i]
        # target = c - nums[i] >= 2 * nums[i]
        # 
        res = []
        for i in range(len(nums)-2):
            if i - 1 >= 0 and nums[i] == nums[i - 1]:
                continue
            target = -nums[i]
            if target < 2 * nums[i]:
                break

            l, r = i + 1, len(nums) - 1
            while l < r:
                if l > i + 1 and nums[l] == nums[l - 1]:
                    l += 1
                    continue
                s = nums[l] + nums[r]
                if s == target:
                    res.append([nums[i], nums[l], nums[r]])
                    l += 1
                    r -= 1
                elif s < target:
                    l += 1
                else:
                    r -= 1

            
        return res