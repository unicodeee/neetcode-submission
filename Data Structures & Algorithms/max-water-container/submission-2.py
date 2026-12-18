class Solution:
    def maxArea(self, heights: List[int]) -> int:
        
        
        #// maximize: width & height


        # height
        #// pick 2 bar, height is min(bar1, bar2)

        # width
        #idx_bar2 - idx_bar1


        # sort --> not 


        # calculate all possible containers pick the max: 
        # max heap: 

        s = heights

        #
        res = 0
        l, r = 0, len(s) - 1

        while l < r:

            w = r - l
            h = min(s[l], s[r])
            rain = w * h

            if rain > res: res = rain
            if s[l] < s[r]:
                l += 1
            elif s[l] >= s[r]: r -= 1

        return res


        


