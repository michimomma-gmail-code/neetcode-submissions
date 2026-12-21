class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l, r = 0, len(heights) - 1

        res = 0

        while l < r:
            hl, hr = heights[l], heights[r]
            res = max(res, (r - l) * min(hl, hr))
            if hl < hr:
                l += 1
            else:
                r -= 1

        return res

