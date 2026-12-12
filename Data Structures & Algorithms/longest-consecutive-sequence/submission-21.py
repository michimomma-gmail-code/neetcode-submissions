class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        num_set = set(nums)
        max_len = 0

        for i, num in enumerate(nums):
            if num not in num_set:
                continue
            num_set.discard(num)
            cur_len = 1 
            j = 1
            while (num + j) in num_set:
#                print(num + j, " is in +")
                cur_len += 1
                num_set.discard(num + j)
                j += 1

            j = 1
            while (num - j) in num_set:
#                print(num - j, " is in -")
                cur_len += 1
                num_set.discard(num - j)
                j += 1
            
#            print("cur_len = ", cur_len)
            max_len = max(cur_len, max_len)

        return max_len