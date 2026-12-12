class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        max_freq = len(nums)
        freq = Counter(nums)
        bucket = defaultdict(list)
        for num in freq:
            bucket[freq[num]].append(num)
        
        res = []
        for i in range(max_freq, -1, -1):
            if len(bucket[i]) > 0:
                for num in bucket[i]:
                    res.append(num)
                    if len(res) == k:
                        return res
                
            
            