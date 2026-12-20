class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:

        if len(ransomNote) > len(magazine):
            return False
            
        freq = Counter(magazine)

        for char in ransomNote:
            freq[char] -= 1
            if freq[char] < 0:
                return False

        return True