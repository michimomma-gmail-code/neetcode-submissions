class NumArray:

    def __init__(self, nums: List[int]):
        self.cums = []
        running = 0
        for num in nums:
            running += num
            self.cums.append(running)

    def sumRange(self, left: int, right: int) -> int:
        return self.cums[right] - self.cums[left - 1] if left >= 1 else self.cums[right]


# Your NumArray object will be instantiated and called as such:
# obj = NumArray(nums)
# param_1 = obj.sumRange(left,right)