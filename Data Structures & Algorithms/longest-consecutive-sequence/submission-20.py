class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        freq = Counter(nums)
        print(freq)
        max_len = 0

        for i, num in enumerate(nums):
            if num not in freq:
                continue
            freq.pop(num)
            cur_len = 1 
            j = 1
            while (num + j) in freq:
#                print(num + j, " is in +")
                cur_len += 1
                freq.pop(num + j)
                j += 1

            j = 1
            while (num - j) in freq:
#                print(num - j, " is in -")
                cur_len += 1
                freq.pop(num - j)
                j += 1
            
#            print("cur_len = ", cur_len)
            max_len = max(cur_len, max_len)

        return max_len