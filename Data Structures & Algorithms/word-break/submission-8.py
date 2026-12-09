class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        n = len(s)
        dp = [False] * (n + 1)
        dp[0] = True

        for i in range(n + 1):
            for w in wordDict:
                if dp[i]:
                    if s[i:(i + len(w))] == w:
                        dp[i + len(w)] = True
            
        
        return dp[n]