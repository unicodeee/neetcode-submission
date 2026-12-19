class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        

        L = [1] * len(nums)

        for i in range(len(nums) -1, -1 , -1):
            for j in range(i + 1, len(nums)):
                if nums[i] < nums[j]:
                    L[i] = max(L[j] + 1, L[i])
                
        print(L)
        return max(L)

        