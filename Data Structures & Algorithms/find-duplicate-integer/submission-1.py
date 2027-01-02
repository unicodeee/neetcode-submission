class Solution:
    def findDuplicate(self, nums: List[int]) -> int:

        
        slow, fast = 0, 0

        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]
            # print("slow, fast", slow, fast)

            if slow == fast: break
        
        slow2 = 0
        # print(slow, fast)
        while slow != slow2:
            slow = nums[slow]
            slow2 = nums[slow2]
            # print(slow, slow2)
        

        return slow2
        
        


