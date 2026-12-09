class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        
        res = []
        heap = []

        for i in range(k):
            heapq.heappush(heap, (-nums[i], i))

        res.append(-heap[0][0])

        for r in range(k, len(nums)):
            # e.g., k = 3, r = 3, window = [2 1 0], l = (1, (2, 3))
            #.             r = 4, window = [(2) 1 0 4], l = (2, (3, 4))
            # when window size = k, add nums[r]
#            n_l = nums[r-k] # -- remove
#            n_r = nums[r] # -- add

            heapq.heappush(heap, (-nums[r], r))
            # remove old ones
            l = r - k # 3 - 3 + 1 = 1
            # k = 5, r = 7, l = 2
#            print(f'l = {l}, {heap[0]}')
            while heap[0][1] <= l:
#                print(f'remove l={l}')
                heapq.heappop(heap)

            res.append(-heap[0][0])

        return res

    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        res = []
        q = deque()

        l = 0

        for r in range(len(nums)):

            while q and nums[q[-1]] < nums[r]:
                q.pop()
            q.append(r)

            if l > q[0]: #q[0] is minimum index & max nums[q[0]]
                q.popleft()
            # (1,2,3),4   2 >= 3-1
            if r >= k - 1 : # 3 > 3-2
                res.append(nums[q[0]])
                l += 1

        return res

    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:

        q = deque()
        l = 0
        res = []
        for r in range(len(nums)):
            
            while q and nums[q[-1]] < nums[r]:
                q.pop()
            q.append(r)

#            print( [nums[q[i]] for i in range(len(q))] )

            while q[0] <= r - k:
                q.popleft()

            if r >= k - 1:
                res.append(nums[q[0]])

        return res


    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        maxheap = []
        res = []
        for r in range(len(nums)):
            l = r - k + 1 # l = 0, r = 2, k = 3

            heapq.heappush(maxheap, (-nums[r], r))

            if l < 0:
                continue

            res.append(-maxheap[0][0])
#            print(maxheap, nums[l])
            while maxheap and nums[l] >= -maxheap[0][0] and maxheap[0][1] <= l:
                heapq.heappop(maxheap)
            



        return res
























