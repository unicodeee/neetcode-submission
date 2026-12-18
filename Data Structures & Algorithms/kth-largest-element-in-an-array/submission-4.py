class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        

        import heapq

        heap = []

        heapq.heapify(heap)
        

        hs = collections.defaultdict(int)
        for n in nums:
            heapq.heappush(heap, -n)
            hs[n] += 1

    
        res = 0
        while k >0:
            res = heapq.heappop(heap)
            if hs[res] > 1:
                continue
            k -= 1


            # if heap[i] == prev:
            #     prev = heapq.heappop(heap)
            # else:
            #     k -= 1
            #     prev = heapq.heappop(heap)
            
        return - res
            

        
        