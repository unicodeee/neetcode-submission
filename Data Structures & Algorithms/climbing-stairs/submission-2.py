class Solution:
    def climbStairs(self, n: int) -> int:
        

        def c(n):
            if n < 0:
                return 0
            if n == 0:
                return 1
            elif n == 1:
                return 1
            else: return c(n - 1) + c(n-2)

        
        return c(n)