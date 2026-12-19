class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()

        res = []
        target = 0
        n = len(nums)
        for i in range(n - 2):
            
            if not (nums[i] <= target / 3):
                return res

            if i > 0 and nums[i] == nums[i - 1]:
                continue

            n1 = nums[i]
            
            l, r = i + 1, n - 1

            while l < r:
                if l > i + 1 and nums[l - 1] == nums[l]:
                    l += 1
                    continue

                n2, n3 = nums[l], nums[r]
                total = n1 + n2 + n3

                if total == target:
                    res.append([n1, n2, n3])
                    l += 1
                    r -= 1
                elif total < target:
                    l += 1
                else:
                    r -= 1

        return res