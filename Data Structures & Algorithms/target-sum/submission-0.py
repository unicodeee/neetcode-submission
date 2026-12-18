class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        
        memo = {}

       

        def dfs(i, amt):
            if i == len(nums):
                if not amt == target:
                    return 0
                return 1
            

            if (i, amt) in memo:
                return memo[(i, amt)]
            
            memo[(i, amt)] = dfs(i + 1, amt + nums[i]) + dfs(i + 1, amt - nums[i])

            return memo[(i, amt)]
        

        return dfs(0, 0)
            
            