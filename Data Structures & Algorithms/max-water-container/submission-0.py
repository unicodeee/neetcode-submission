class Solution:
    def maxArea(self, heights: List[int]) -> int:

        # h = min(heights[p1], heights[p2])
        # w = p2 - p1
        # water = h * w

        p1, p2 = 0, len(heights) - 1
        # h = min(heights[p1], heights[p2])
        # w = p2 - p1


        water = min(heights[p1], heights[p2]) * (p2 - p1)
        

        # // if the next col is higher 

        while (p1 < p2):
        
            # // if p1 < p2 
            #     // --> move p1 
            #     // --> update water
            if heights[p1] <= heights[p2]:
                p1 += 1
                water = max(water, min(heights[p1], heights[p2]) * (p2 - p1)) 
                
            else:
                p2 -= 1
                water = max(water, min(heights[p1], heights[p2]) * (p2 - p1)) 
        
            # // if p1 >= p2 
            #     // --> move p2 
            #     // --> update water
        
        # // p2 pass p1
        return water

        