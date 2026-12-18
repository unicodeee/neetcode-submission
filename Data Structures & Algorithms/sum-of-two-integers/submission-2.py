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
        

        if a > mask // 2:
            return ~ (a ^ (mask))
        return a
        

        return a
        


        

