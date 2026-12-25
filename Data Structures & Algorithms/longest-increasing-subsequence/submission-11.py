class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        
        def bisect_left(indata, target):
            l, r = 0, len(indata)
            while l < r:
                mid = (r - l) // 2 + l
                if indata[mid] < target:
                    l = mid + 1
                else:
                    r = mid

            return l

        tail = []
        for num in nums:
            index = bisect_left(tail, num)
            if index == len(tail):
                tail.append(num)
            else:
                tail[index] = num

        return len(tail)