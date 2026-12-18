class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        hs = set(nums.copy())


        print(hs)

        res = 0

        for n in nums:

            
            # find consecutive smaller

            val = n
            print("a", n)

            while val - 1 in hs:
                val = val - 1
                print(val)
            
            print()

        

            sequence = n + 1 - val

            print("sq", sequence)
            res = max(sequence, res)

        return res
        

            
        
