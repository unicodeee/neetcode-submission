import heapq

class Twitter:
    

    def __init__(self):
        self.heap = []
        self.time = 0


        self.sub = {}

        self.tempt = deque()


        

    def postTweet(self, userId: int, tweetId: int) -> None:
    
        self.time += 1
        heapq.heappush(self.heap, (-self.time, userId, tweetId))
        return

    def getNewsFeed(self, userId: int) -> List[int]:
        count = 0
        res = []
        while  count < 10 and self.heap:
            top = heapq.heappop(self.heap) # (time, userId, tweetId)
            time, uid, tweetId = top

            if uid == userId or (userId in self.sub and uid in self.sub[userId]):
                res.append(tweetId)
                count += 1
            self.tempt.append(top)
        
        while self.tempt:
            heapq.heappush(self.heap, self.tempt.popleft())
            

        return res
            

    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId not in self.sub:
            self.sub[followerId] = set()
        self.sub[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followerId in self.sub:
            self.sub[followerId].discard(followeeId)




