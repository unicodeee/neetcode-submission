class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        res = nums[0]

        curMax = nums[0]
        curMin = nums[0]
        for i in range(1, len(nums)):
            n = nums[i]
            tmp = curMax * n
            curMax = max(curMax * n, curMin * n,  n)
            
            curMin = min(tmp, curMin * n, n)
            res = max(res, curMax)
        return res

# max
# max > min
# min if negative

# 1,2,-3.   

# 12 2-3.  -6.   ->.  -4.  

# 12-3. -6

# + +. +  (mul max)
# +. - -  ( mul max)
# + +. -

# -. + +  (remain) 
# - - -.  ( mul min)
# - + -.

#       a  -4 = -4 * a 

         