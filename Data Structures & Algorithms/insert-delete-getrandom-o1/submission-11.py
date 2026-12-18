import random
class RandomizedSet:

    def __init__(self):
        # get O(1) -> hashmap
        # insert O(1) -> linked list, list inplace 
        # remove O(1) -> get (exisence), list, hashmap
        self.cache = []
        self.val2index = {}

    def insert(self, val: int) -> bool:
        if val not in self.val2index:
            self.cache.append(val)
            self.val2index[val] = len(self.cache) - 1
            return True
        else:
            return False

    def remove(self, val: int) -> bool:
        if val not in self.val2index:
            return False
        
        idx = self.val2index[val]
        repl = self.cache[-1]
        self.cache[idx] = repl
        self.cache.pop()
        self.val2index[repl] = idx
        self.val2index.pop(val)

        return True

    def getRandom(self) -> int:
        idx = random.randint(0, len(self.cache) - 1)
        return self.cache[idx]


# Your RandomizedSet object will be instantiated and called as such:
# obj = RandomizedSet()
# param_1 = obj.insert(val)
# param_2 = obj.remove(val)
# param_3 = obj.getRandom()