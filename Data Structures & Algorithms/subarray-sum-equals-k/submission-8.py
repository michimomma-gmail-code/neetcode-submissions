class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        # save running sum (cums) - right
        # cums[right] - cums[left] = k
        # -> find cums[right] - k  in cums
        
        running = 0
        cums = {0:1}
        res = 0
        for num in nums:
            running += num

            target = running - k
            if target in cums:
                res += cums[target]

            cums[running] = cums.get(running, 0) + 1

#        print(cums)

        return res