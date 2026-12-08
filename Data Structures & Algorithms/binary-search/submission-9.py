class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums) - 1
        count = 0
        while l <= r :
            mid = l + (r - l) // 2
            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                l = mid + 1
            else:
                r = mid - 1

#            print(f'mid = {mid}, l = {l}, r = {r}')
        return -1






    def search(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums) - 1
        if nums[l] == target:
            return l
        if nums[r] == target:
            return r

        while l < r:
            mid = l + (r - l) // 2 

            if nums[mid] == target:
                return mid
            
            if nums[mid] < target:
                l = mid + 1
            else:
                r = mid 

        return -1



    def search(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums)

        while l < r:
            mid = l + (r - l) // 2 
            if nums[mid] < target:
                l = mid + 1
            else:
                r = mid 

        if l < len(nums) and nums[l] == target:
            return l
        else:
            return -1










