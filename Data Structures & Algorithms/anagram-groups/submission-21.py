class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        group = defaultdict(list)

        for stri in strs:
            charkey = [0] * 26
            for char in stri:
                idx = ord(char) - ord('a')
                charkey[idx] += 1
            
            group[tuple(charkey)].append(stri)
            

        return( list(group.values()) )