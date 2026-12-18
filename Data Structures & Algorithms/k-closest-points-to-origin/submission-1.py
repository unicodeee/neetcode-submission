class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        distances = [((p[0])**2 + (p[1])**2, p) for p in points]

        heapq.heapify(distances)
        arr = []
        for i in range(k):
            arr.append(heapq.heappop(distances)[1])
        
        return arr