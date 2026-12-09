class TrieNode:
    def __init__(self):
        self.children = {} # {char :TrieNode()}
        self.end_of_word = False

class WordDictionary:

    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        cur = self.root
        for w in word:
            if w not in cur.children:
                cur.children[w] = TrieNode()
            cur = cur.children[w]
        cur.end_of_word = True

    def search(self, word: str) -> bool:
        cur = self.root
        for w in word:
            if w not in cur.children:
                return False
            cur = cur.children[w]
        
        return cur.end_of_word

    def search(self, word: str) -> bool:

        def dfs(cur, idx):
            if idx >= len(word):
                return cur.end_of_word
            
            # if w[idx] == ".":
            #     dfs(cur, idx + 1)
            
            if word[idx] == ".":
                for c in cur.children:
                    if dfs(cur.children[c], idx + 1):
                        return True


            elif word[idx] in cur.children:
                if dfs(cur.children[word[idx]], idx + 1):
                    return True
            else:
                return False
            
            return False

        return dfs(self.root, 0)

