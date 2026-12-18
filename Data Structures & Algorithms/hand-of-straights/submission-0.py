class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        
        n = groupSize

        

        box = collections.defaultdict(int)


        box = [0]*1001
        for h in hand:
            box[h] += 1
        
        p = 0

        while p < len(box):
            if box[p] == 0:
                p += 1
                continue

            for i in range(n):
                cardIndex = p + i 
                box[cardIndex] -= 1
                if box[cardIndex] < 0:
                    return False
        

        return True
                

       
