class RandomizedSet:

    def __init__(self):
        self.array = []
        self.val2index = {}

    def insert(self, val: int) -> bool:
        if val not in self.val2index:
            self.array.append(val)
            self.val2index[val] = len(self.array) - 1
            return True
        return False


    def remove(self, val: int) -> bool:
        if val in self.val2index:
            idx = self.val2index[val]
            swapped = self.array[-1]
            # need to swap with end of list
            self.array[idx] = swapped
            self.array.pop()
            self.val2index[swapped] = idx
            self.val2index.pop(val)
            return True
        
        return False

    def getRandom(self) -> int:
        ridx = random.randint(0, len(self.array) - 1)
        return self.array[ridx]


# Your RandomizedSet object will be instantiated and called as such:
# obj = RandomizedSet()
# param_1 = obj.insert(val)
# param_2 = obj.remove(val)
# param_3 = obj.getRandom()