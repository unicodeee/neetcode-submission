class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        

        from collections import defaultdict

        ht = defaultdict(int)

        for i, n in enumerate(nums):
            offset = target - n
            if offset in ht:
                return [ht[offset], i]
            

            ht[n] = i
        
        return []
        

        