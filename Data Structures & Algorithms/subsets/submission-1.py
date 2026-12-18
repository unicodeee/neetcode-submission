class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        
        result = []
    
        p = 0
        def sub(p, t):
            
            tempt = t[:]
            if p == len(nums):
                result.append(tempt)
                return
            
            tempt.append(nums[p])
        
            sub(p + 1, tempt)
        
            tempt.pop()
            sub(p + 1, tempt)


        sub(0, [])
        return result