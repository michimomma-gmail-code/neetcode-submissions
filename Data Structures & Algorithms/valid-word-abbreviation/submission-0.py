class Solution:
    def validWordAbbreviation(self, word: str, abbr: str) -> bool:
        
        i = j = 0 # i: word, j: abbr

        while i < len(word) and j < len(abbr):

            if abbr[j].isdigit():
                if abbr[j] == "0":
                    return False

                temp = []
                while j < len(abbr) and abbr[j].isdigit():
                    temp.append(abbr[j])
                    j += 1

                num = 0
                for k in range(len(temp)):
                    num += 10 ** (len(temp) - k - 1) * int(temp[k])
                i += num
            else:
                if abbr[j] != word[i]:
                    return False
                i += 1
                j += 1

        return i == len(word) and j == len(abbr)
