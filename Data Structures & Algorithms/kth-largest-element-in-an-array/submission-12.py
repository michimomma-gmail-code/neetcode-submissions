import random
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        # target = len(nums) - k
        # lb, i, ub
        # lo -> i <-hi
        # 
        target = len(nums) - k
        lb, ub = 0, len(nums) - 1

        while True:
            lt, gt = lb, ub
            i = lt

            p = nums[random.randint(lb, ub)]

            while i <= gt:
                
                if nums[i] < p:
                    nums[lt], nums[i] = nums[i], nums[lt]
                    i += 1
                    lt += 1
                elif nums[i] > p:
                    nums[i], nums[gt] = nums[gt], nums[i]
                    gt -= 1
                else:
                    i += 1

            if gt < target:
                lb = gt + 1
            elif lt > target:
                ub = lt - 1
            else:
                return p

        
        