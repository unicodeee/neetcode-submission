class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        res = []

        res.append([])

        nums.sort()

        def dfs(subset: [], i):

            
            if i >= len(nums):
                return

            subset.append(nums[i])
            res.append(subset.copy())
            dfs(subset, i+1)

            subset.pop()

            while i + 1 < len(nums) and nums[i] == nums[i + 1]:
                i += 1
            dfs(subset, i+1)

        
        dfs( [], 0)

        return res
            
                
            
        