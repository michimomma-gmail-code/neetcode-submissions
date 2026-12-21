class Solution:
    def validWordAbbreviation(self, word: str, abbr: str) -> bool:
        
        if len(word) < len(abbr):
            return False

        # i: word, j: abbr
        i = j = 0
        while i < len(word) and j < len(abbr):

            if abbr[j].isdigit():
                if abbr[j] == "0":
                    return False
                num = 0
                while j < len(abbr) and abbr[j].isdigit():
                    num = 10 * num + int(abbr[j])
#                    print(abbr[j])
                    j += 1
                    
                i += num

            elif word[i] != abbr[j]:
                return False

            else:
                i += 1
                j += 1

        return i == len(word) and j == len(abbr)