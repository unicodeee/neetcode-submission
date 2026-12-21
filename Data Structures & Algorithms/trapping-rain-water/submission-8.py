class Solution:
    def trap(self, height: List[int]) -> int:
        h = height
        if not height:
            return 0

        l, r = 0, len(h) - 1
        leftmax, rightmax = h[l], h[r] 

        
        res = 0
        while l < r:
            

            if leftmax <= rightmax:
                l += 1
                leftmax = max(leftmax, h[l])
                res += max(0, leftmax - h[l])

            else:
                r -= 1
                rightmax = max(rightmax, h[r])
                res += max(0, rightmax - h[r])
        return res