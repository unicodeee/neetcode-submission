class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        

        stack = []
        
        maxArea = 0 # 0: i , 1 val

        
        for i, val in enumerate(heights):
            
            
            
            start = i

            
               


            while (stack and heights[i] < stack[-1][1]) :
                left, h = stack.pop()
                
                maxArea = max(maxArea, h * (i - left))
                print("area: ", h * (i - left))
                start = left

            # if not stack or val >= stack[-1][1]:
                
            stack.append((start, val))

            print(i, maxArea)
            print(stack)


        # when end of list but some elemets are still not poped (didn't calculate rectangle for this element)
        for i, h in stack:
            maxArea = max(maxArea, h * (len(heights) - i))
         # heights=[0,1,2,3,4,5]
         # heights=[7,1,7,2,2,4]       

        return maxArea






