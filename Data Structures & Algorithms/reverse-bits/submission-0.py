class Solution:
    def reverseBits(self, n: int) -> int:
        

        res = 0

        for i in range(32):
            is_1 = (n >> i) & 1
            
            if is_1: res |= (1 << 31 - i )
        

        return res
            

        