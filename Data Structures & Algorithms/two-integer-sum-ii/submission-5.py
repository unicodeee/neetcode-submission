class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        
        h = {}

        
        for i, val in enumerate(numbers):
            if val in h: return [ h[val], i + 1]
            h[target - val] = i + 1 

        return
        