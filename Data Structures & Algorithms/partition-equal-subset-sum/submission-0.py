class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        


        if sum(nums) % 2:
            return False
        dp = set()

        for n in (nums):
            

            newDp = dp.copy()

            for x in dp:
                newDp.add(n + x)

            newDp.add(n)

            dp = newDp

            print(dp)
        return sum(nums) // 2 in dp
                
            

        