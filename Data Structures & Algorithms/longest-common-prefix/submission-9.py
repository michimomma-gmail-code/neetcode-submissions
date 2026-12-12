class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        prev_prefix = strs[0]
        for i in range(1, len(strs)):
            j = 0
            word = strs[i]
            while j < min(len(prev_prefix), len(word)) and prev_prefix[j] == word[j]:
                j += 1
            prev_prefix = prev_prefix[0:j]
        
        return prev_prefix if len(prev_prefix) > 0 else ""