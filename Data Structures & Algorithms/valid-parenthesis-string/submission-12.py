class Solution:
    def checkValidString(self, s: str) -> bool:
    
        minLeft, maxLeft = 0, 0

        for c in s:
            if c == "(":
                minLeft += 1
                maxLeft += 1
            if c == ")":
                minLeft -= 1
                maxLeft -= 1
            if c == "*":
                minLeft -= 1
                maxLeft += 1

                # if minLeft < 0: minLeft = 0
            if maxLeft < 0: return False
            if minLeft < 0: minLeft = 0 # minLeft can't be negative / can;t have negative number of (
        


        return minLeft == 0
        


