class Solution:
    def rob(self, nums: List[int]) -> int:
        

        mapp = defaultdict(int)
        

        def rob(i):
            
            if i == 0: return nums[0]
            if i == 1: return max(nums[1], nums[0])

            if mapp[i]: return mapp[i]
            
            val = max(rob(i - 2) + nums[i], rob(i - 1))
            mapp[i] = val
            return val
        
        return rob(len(nums) - 1)