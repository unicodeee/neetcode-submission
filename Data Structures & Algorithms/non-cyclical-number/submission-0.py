class Solution:
    def isHappy(self, n: int) -> bool:
        

        def sumOfSquare(n: int):

            s = 0
            while n != 0:

                
                s += (n % 10) * (n % 10)

                n //= 10
            return s

        hSet = set()

        while n != 1:
            if n in hSet:
                return False
            hSet.add(n)
            n = sumOfSquare(n)
            
        
        return True