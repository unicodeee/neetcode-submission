class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        
        
        stack = [] # i, h - 0, 1

        maxArea = heights[0]


        for i, h in enumerate(heights):

            start = i

            while stack and h < stack[-1][1]:


                left, height = stack.pop()  
                top_rec_area = height * (i - left)

                maxArea = max(maxArea, top_rec_area)

                start = left

            stack.append((start, h))

        for left, height in stack:
            top_rec_area = height * (len(heights) - left)
            maxArea = max(maxArea, top_rec_area)
        
        return maxArea





            
        