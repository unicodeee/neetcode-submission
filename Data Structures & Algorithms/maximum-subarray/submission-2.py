class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        
        l, r = 0, 0

        res = nums[0]

        curr = 0
        
        while r < len(nums):
            
            curr = curr + nums[r]
            res = max(res, curr)
            print(curr)
            if curr < 0:
                r = r + 1
                curr = 0
                continue
            

            r += 1

        
        return res