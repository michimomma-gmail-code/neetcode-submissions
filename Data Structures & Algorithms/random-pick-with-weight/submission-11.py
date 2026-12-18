class Solution:

    def __init__(self, w: List[int]):
        cums = []
        running = 0
        for wi in w:
            running += wi
            cums.append(running)

        self.cums = cums
        self.total = running
    

    def pickIndex(self) -> int:
        
        target = random.randint(1, self.total)

        l, r = 0, len(self.cums) - 1

        while l < r:
            mid = (r - l) // 2 + l
            if self.cums[mid] < target:
                l = mid + 1
            else:
                r = mid
        
        return l




# Your Solution object will be instantiated and called as such:
# obj = Solution(w)
# param_1 = obj.pickIndex()