class MedianFinder:
    

    
    def __init__(self):

        self.odd = False
        self.l = [] # max heap
        self.r = [] # min heap

        
        

    def addNum(self, num: int) -> None:
        
        import heapq

        # default put in maxHeap:
        
        heapq.heappush(self.l, -num)
        

        
        

        if self.r and self.l and -self.l[0] > self.r[0]:
            heapq.heappush(self.r, - heapq.heappop(self.l))


# check balance
        bal = len(self.r) - len(self.l)
        # > 1: pop right add to left
        if bal > 1:
            heapq.heappush(self.l, - heapq.heappop(self.r))
        # < 1: pop left add to right
        elif bal < -1:
            heapq.heappush(self.r, - heapq.heappop(self.l))
        
        return
        # return 
        



        # if len(minheap) (right) > maxheap left (right - left > 0)
        
        

    def findMedian(self) -> float:
        # if len(minheap) (right) > maxheap left (right - left > 0)
        

        bal = len(self.r) - len(self.l)

        if bal > 0:
            return self.r[0]


        elif bal < 0:
            return  - self.l[0]
        # return ((self.r[0] - self.l[0] ))

        return (self.r[0] - self.l[0] ) / 2
        
        # if right > left: right[0]
        # if left > right: left[0]
        
        # return l + r [0] / 2
        
        
        