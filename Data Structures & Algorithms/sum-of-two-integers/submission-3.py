class Solution:
    def getSum(self, a: int, b: int) -> int:

        mask = 0xffffffff
        tmp = ((a & b) << 1) & mask
        a = (a ^ b) & mask
        b = tmp

        while b:
            tmp = ((a & b) << 1) & mask
            a = (a ^ b) & mask
            b = tmp
        

        if a >> 31 != 0:
            return ~ (a ^ (mask))
        return a
        


        


        

