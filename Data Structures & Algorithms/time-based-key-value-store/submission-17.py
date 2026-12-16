class TimeMap:

    def __init__(self):
        self.kv = defaultdict(list)
        # self.kv[k] = [(time, val)]

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.kv[key].append( (timestamp, value) )
#        print(self.kv)
    def get(self, key: str, timestamp: int) -> str:
        
        if key not in self.kv:
            return ""

        lst = self.kv[key]

        l, r = 0, len(lst)

        target = timestamp
        while l < r:
            mid = (r - l) // 2 + l
            if lst[mid][0] <= target:
                l = mid + 1
            else:
                r = mid

        # if l == len(lst):
        #     return ""

        return lst[l - 1][1] if l > 0 else ""



        
