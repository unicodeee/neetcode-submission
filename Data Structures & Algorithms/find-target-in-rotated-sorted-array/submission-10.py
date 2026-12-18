class Solution:
    def search(self, nums: List[int], target: int) -> int:
        
        l, r = 0, len(nums) - 1
  
        

        while l <= r:
            m = (r + l) // 2
            print(m, l , r)

            if target == nums[m]:
                return m # 1: 1

            # mid cut left increasing


            if nums[l] <= nums[m]:
                if nums[l] <= target <= nums[m]:
                    r = m - 1
                else: 
                    l = m + 1
            else: 
                if nums[m] <= target <= nums[r]:
                    l = m + 1
                else: 
                    r = m - 1
        
        

        return -1