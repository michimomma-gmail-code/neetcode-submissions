class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        
        task_freq = Counter(tasks)

        maxheap = []
        for freq in task_freq.values():
            maxheap.append(-freq)
        heapq.heapify(maxheap)

        waitq = deque()
        
        time = 0
        while maxheap or waitq:
            time += 1

            if maxheap:
                neg_freq = heapq.heappop(maxheap)
                neg_freq += 1

                if neg_freq < 0:
                    # put in waitq
                    waitq.append( (neg_freq, time + n) )

            if waitq and waitq[0][1] == time:
                _nfreq, _time = waitq.popleft()
                heapq.heappush(maxheap, _nfreq)

        
        return time