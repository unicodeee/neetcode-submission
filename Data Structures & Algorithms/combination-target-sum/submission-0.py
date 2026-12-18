class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        

        result = []

        def dfs(p, arr):
            if sum(arr) == target:
                result.append(arr[:])
                return

            if p >= len(nums) or sum(arr) > target:
                return

            arr.append(nums[p])
            dfs(p, arr)
            
            arr.pop()

    

            
            
            dfs(p + 1, arr)
            

        dfs(0, [])
        return result

            