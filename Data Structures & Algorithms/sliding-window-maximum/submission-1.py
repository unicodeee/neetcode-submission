class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        

        import heapq

        h = []

        res = []


        for i in range(k - 1):
            val = nums[i]
            heapq.heappush(h, (-val, i))
        
        # res.append(-h[0][0])

        
            

        for i in range(0, len(nums)-k+1):
            index = i + k - 1
            val = nums[index]
            heapq.heappush(h, (-val, index))
           
            while not i <= h[0][1] < i + k:
                heapq.heappop(h)

            res.append(-h[0][0])

        

        
        return res

        