class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        
        freq = Counter(tasks)

        maxheap = [ (-f, 0)  for tsk, f in freq.items() ]
        heapq.heapify(maxheap)

        que = deque()

        time = 0
        while maxheap or que:
            if maxheap:
                nf, tsk = heapq.heappop(maxheap)
                if nf + 1 < 0:
                    que.append( (nf + 1, time + n) )

            while que and time == que[0][1]:
                _nf, _time = que.popleft()
                heapq.heappush(maxheap, (_nf, _time))

            time += 1
        
        return time
