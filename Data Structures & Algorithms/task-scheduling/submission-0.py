class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        import heapq
        
        from collections import Counter

        
        heap = []

        freq = Counter(tasks)

        for key in freq:
            heap.append(-freq[key])

        heapq.heapify(heap)


        q = deque()

        time = 0

        while heap or q:
            
            time += 1
           

            if heap:
                top = heapq.heappop(heap)
                if top + 1 != 0:
                    q.append((top + 1, time + n))

            if q:
                if q[0][1] == time:
                    heapq.heappush(heap, q.popleft()[0]) # freq, time
            
        

        return time
                
         
        

        