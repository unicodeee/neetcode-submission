class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        
        res = 0
        for n in nums:
            print(n)
            res ^= n


        print()
        for i in range(len(nums) + 1):

            print(i)
            res ^= i
        

        return res