class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        

        # sort


        nums.sort()
        print("nums: ", nums)
        
        res = []
        


        # [..., n - 3, n - 2 , n -1] n
        i = 0
        for i in range(len(nums) - 2):
            if i > 0 and nums[i] == nums[i - 1]:
                
                continue
            
            
            j, k = i + 1, len(nums) - 1

            
            while j < k:
                val = nums[i] + nums[j] + nums[k]
                if val < 0:
                    j += 1
                    while j < k and nums[j] == nums[j-1]: j += 1
                
                elif val > 0:
                    k -= 1
                    while j < k and nums[k] == nums[k + 1]: k -= 1

                else: 
                    res.append([nums[i], nums[j], nums[k]])
                    j += 1
                    while j < k and nums[j] == nums[j-1]: j += 1
                    k -= 1
                    while j < k and nums[k] == nums[k + 1]: k -= 1


            i += 1
        

        return res
                