class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        
        freq = Counter(tasks)

        maxheap = [ -f  for f in freq.values() ]
        heapq.heapify(maxheap)

        que = deque()

        time = 0
        while maxheap or que:
            time += 1
            if not maxheap:
                time = que[0][1]

            if maxheap:
                nf = heapq.heappop(maxheap)
                if nf + 1 < 0:
                    que.append( (nf + 1, time + n) )

            while que and time == que[0][1]:
                _nf, _time = que.popleft()
                heapq.heappush(maxheap, _nf)

        
        return time
