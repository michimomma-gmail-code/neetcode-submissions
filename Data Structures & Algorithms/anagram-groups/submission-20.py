class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        group = defaultdict(list)
        for i, word in enumerate(strs):
            s = [0] * 26
            for char in word:
                num = ord(char) - ord('a')
                s[num] += 1
            group[tuple(s)].append(word)

        return list(group.values())