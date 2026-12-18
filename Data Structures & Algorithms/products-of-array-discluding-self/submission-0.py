class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        N = len(nums)
        pref = [1]*N 



        acc = 1

        for i in range(1, len(nums)):
            acc *= nums[i-1]
            pref[i] = acc


        suff = [1]*N 
        acc = 1
        for i in range(len(nums) -1 -1, -1, -1):
            acc *= nums[i + 1]
            suff[i] = acc


        print(pref)

        print(suff)


        res = []
        for i in range(len(nums)):
            res.append(pref[i] * suff[i])



        return res
            
        
