class Solution:

    def __init__(self, w: List[int]):
        self.prefix = []
        running = 0
        for _w in w:
            running += _w
            self.prefix.append(running)

        self.total = running

    def pickIndex(self) -> int:
        # range [ 0, len(w) - 1]
        # w = [1, 3]
        # weight 0 = 1/4
        # weight 1 = 3/4

        target = random.randint(1, self.total)

        l, r = 0, len(self.prefix)

        while l < r:
            mid = (r + l) // 2
            if target > self.prefix[mid]:
                l = mid + 1
            else:
                r = mid
        
        return l 



# Your Solution object will be instantiated and called as such:
# obj = Solution(w)
# param_1 = obj.pickIndex()