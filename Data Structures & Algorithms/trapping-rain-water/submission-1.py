class Solution:
    def trap(self, height: List[int]) -> int:


        n = len(height)

        res = 0
        leftMax = [0] * n


        rightMax= [0] * n

        

        leftMax.append(height[0])

        rightMax.append(height[-1])

        lMax = height[0]

        rMax = height[-1]

        for i in range(1, n - 1):
            lMax = max(lMax, height[i])

            leftMax[i] = lMax

        
        for i in range(n - 1, 0, -1):
            rMax = max(rMax, height[i])
            rightMax[i] = rMax


        print(leftMax)

        print(rightMax)


        water = []
        
        for i, h in enumerate(height):
            rain = min(leftMax[i], rightMax[i]) - h
            water.append(rain)
            res += max(rain, 0)


        print(water)
        return res
            



    # how to calculate current index's water: min(maxleft, maxright) - current height