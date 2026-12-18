class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        result = []

        for i in range(len(nums) - 2):
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            
            j, k = i + 1, len(nums) - 1
            
            while j < k:
                target = nums[i] + nums[j] + nums[k]
                
                if target == 0:
                    result.append([nums[i], nums[j], nums[k]])
                    j += 1
                    k -= 1
                    
                    # Safely skip duplicates for j
                    while j < k and nums[j] == nums[j - 1]:
                        j += 1
                    # Safely skip duplicates for k
                    while j < k and nums[k] == nums[k + 1]:
                        k -= 1
    
                elif target > 0:
                    k -= 1
                else: 
                    j += 1
           
        return result
