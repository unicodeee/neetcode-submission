class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # learn
        from collections import defaultdict
        hs = defaultdict(int)

        for n in nums:

            hs[n] += 1


        print(hs)

        import heapq as hq

        maxheap = []

        for n, frequency in hs.items():
            

            hq.heappush(maxheap, (frequency, n))

            if len(maxheap) > k:
                hq.heappop(maxheap)

        

        res = []
        for i in range(k):
            res.append(hq.heappop(maxheap)[1])

        return res


            
            