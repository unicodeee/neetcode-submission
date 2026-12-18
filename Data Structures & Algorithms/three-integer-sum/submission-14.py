class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:


        nums.sort()
        result = []
        # for each i from 0 to len -2:

        for i in range(len(nums) - 2):
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            
            j, k = i + 1, len(nums) - 1
            
            

            
            
            while j < k:
                
                
                
                target = nums[i] + nums[j] + nums[k]
                # print(i)
                # print(target, nums[i], nums[j] ,nums[k])
                if target == 0:
                    result.append([nums[i], nums[j], nums[k]])
                    j += 1
                    k -= 1
                    while nums[j] == nums[j - 1] and j < k:
                        j += 1
                    # slide j up

                    while nums[k] == nums[k + 1]  and j < k: #
                            # slide k down
                        k -= 1
    
                elif target > 0:
                    k -= 1
                else: 
                    j += 1
           

                # -4,-1,-1,0,1,2
        return result

#                 0 0 0 0 1111 222 3 3 3
    

# -4 0 = -4 --> 0
# -7
#     -5 -4 -3 0 1 2 3 4 5
#         p1.  p2
#       -1 1 0 1 -1   