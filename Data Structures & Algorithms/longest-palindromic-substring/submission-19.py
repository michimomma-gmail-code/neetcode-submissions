class Solution:
    def longestPalindrome(self, s: str) -> str:
        
        max_len = 0
        res = s[0]
        for i in range(len(s)):

            l, r = i, i + 1
            while l < r and l >= 0 and r < len(s):
                if s[l] == s[r]:
                    if max_len < (r - l + 1):
                        res = s[l:(r + 1)]
                        max_len = r - l + 1

                    l -= 1
                    r += 1
                else:
                    break

            l, r = i - 1, i + 1
            while l < r and l >= 0 and r < len(s):
                if s[l] == s[r]:
                    if max_len < (r - l + 1):
                        res = s[l:(r + 1)]
                        max_len = r - l + 1
                    l -= 1
                    r += 1
                else:
                    break

        return res