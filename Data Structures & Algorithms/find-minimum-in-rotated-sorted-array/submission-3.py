from typing import List

class Solution:
    def findMin(self, nums: List[int]) -> int:
        # If the list is not rotated, the first element is the smallest.
        if nums[-1] >= nums[0]:
            return nums[0]

        l, r = 0, len(nums) - 1

        while l < r:
            mid = (l + r) // 2
            
            # Check if mid element is greater than the next element
            if nums[mid] > nums[mid + 1]:
                return nums[mid + 1]
            
            # Check if mid element is less than the previous element
            if nums[mid] < nums[mid - 1]:
                return nums[mid]
            
            # Decide the direction to move
            if nums[mid] > nums[l]:
                l = mid + 1
            else:
                r = mid - 1
        
        return nums[l]
