class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        # window size <= most frequent + k
        # if violate, move left until this satisfied

        freq = {}
        l = 0
        most_freq = 0
        res = 0
        for r in range(len(s)):
            freq[s[r]] = freq.get(s[r], 0) + 1
            most_freq = max(most_freq, freq[s[r]])

            while (r - l + 1) > most_freq + k:
                freq[s[l]] -= 1
                l += 1

            res = max(res, r - l + 1)

        return res