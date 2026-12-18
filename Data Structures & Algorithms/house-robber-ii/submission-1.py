class Solution:
    def rob(self, nums: List[int]) -> int:
        return max(nums[0],self.helper(nums[1:len(nums)]), self.helper(nums[0:len(nums)-1]))

    

    def helper(self, nums):
        r1, r2 = 0, 0
        for n in nums:
            tempt = max(n + r1, r2)
            r1 = r2
            r2 = tempt
        return r2