class Solution:
    def longestPalindrome(self, s: str) -> str:
        
        max_len = 1
        max_idx = (0, 0)

        def search(l, r):
            nonlocal max_len, max_idx
            while l < r and l >= 0 and r < len(s):
                if s[l] == s[r]:
                    if max_len < (r - l + 1):
                        max_idx = (l, r)
                        max_len = r - l + 1

                    l -= 1
                    r += 1
                else:
                    break
    

        for i in range(len(s)):
            
            search(i, i + 1)
            search(i - 1, i + 1)

        return s[max_idx[0] : (max_idx[1]+1)]