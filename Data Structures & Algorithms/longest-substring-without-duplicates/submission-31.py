class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        seen = set()
        res = 0
        l = 0
        for r in range(len(s)):
            # clean up seen before adding s[r]
            # meantime, push l to the boundary
            while s[r] in seen:
                seen.discard(s[l])
                l += 1

            res = max(res, r - l + 1)
            seen.add(s[r])
        
        return res