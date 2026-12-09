class Solution:
    def reorganizeString(self, s: str) -> str:
        maxheap = [ (-v, k) for k, v in Counter(s).items() ]
        heapq.heapify(maxheap)

        prev = None
        res = []

        for _ in range(len(s)):
            if not maxheap:
                return ""

            neg_freq, k = heapq.heappop(maxheap)
            res.append(k)
            neg_freq += 1

            if prev:
                heapq.heappush(maxheap, prev)
#                prev = None

            if neg_freq < 0:
                prev = (neg_freq, k)
            else:
                prev = None
            
        return "".join(res)