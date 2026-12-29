import heapq
from collections import deque

class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:

        count = [0] * 26

        for task in tasks:
            count[ord(task) - ord('A')] += 1

        maxHeap = [-c for c in count if c > 0]
        heapq.heapify(maxHeap)

        q = deque()
        time = 0

        while maxHeap or q:

            time += 1

            if maxHeap:
                cnt = 1 + heapq.heappop(maxHeap)

                if cnt:
                    q.append((cnt, time + n))

            if q and q[0][1] == time:
                heapq.heappush(maxHeap, q.popleft()[0])

        return time