class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        
        import heapq
        from collections import defaultdict
        heap = []
        adj = defaultdict(set)
        for fr, to, w in flights:
            adj[fr].add( (to, w) )# next, w


        res = float("inf")
        
        heapq.heappush(heap, (0, src, -1))
        # print(adj)

        c = 0
        while heap:
            w, node, curr_k = heapq.heappop(heap) # (w, node, k) # node == airport
            # print(c)
            # print("curr: ", (w, node, curr_k) )
            if node == dst:
                # if not res:
                
                res = min(w, res)
                print(res)

            for next_air_port in adj[node]:
                if curr_k < k: 
                    heapq.heappush(heap, (w + next_air_port[1], next_air_port[0], curr_k + 1) )
            
            c += 1
            # print(heap)
            # print()
            # print()
        if not res < float("inf"): return -1
        return res
    
            
            