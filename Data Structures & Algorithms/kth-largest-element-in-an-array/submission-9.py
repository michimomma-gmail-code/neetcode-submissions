import random
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        
        target = len(nums) - k

        lo, hi = 0, len(nums) - 1
#        print(random.randint(lo, hi))

        while True:
            lt, gt = lo, hi
            i = lo
            
            p = nums[random.randint(lo, hi)]

            while i <= gt:
                if nums[i] < p:
                    nums[i], nums[lt] = nums[lt], nums[i]
                    lt += 1
                    i += 1
                elif nums[i] > p:
                    nums[i], nums[gt] = nums[gt], nums[i]
                    gt -= 1
                else:
                    i += 1

            if target < lt:
                hi = lt - 1
            elif target > gt:
                lo = gt + 1
            else:
                return p

