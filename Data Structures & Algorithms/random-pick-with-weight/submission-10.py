class Solution:

    def __init__(self, w: List[int]):
        cum = 0
        self.cums = []
        for wi in w:
            cum += wi
            self.cums.append(cum)
        self.total = cum
    def pickIndex(self) -> int:

        target = random.randint(1, self.total)
        #print(self.cums, ri)
        # ceiling
        l, r = 0, len(self.cums) 
        while l < r:
            mid = (r - l) // 2 + l
            if target > self.cums[mid]:
                l = mid + 1
            else:
                r = mid

        return l 

# Your Solution object will be instantiated and called as such:
# obj = Solution(w)
# param_1 = obj.pickIndex()