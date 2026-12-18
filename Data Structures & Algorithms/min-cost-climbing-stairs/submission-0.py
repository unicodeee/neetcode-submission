class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        

        memoiz = {}
        



        def dp(i):
            if i >= len(cost):
                return 0

            
            if i in memoiz:
                return memoiz[i]

            c = cost[i] + min(dp(i+1), dp(i+2))
            memoiz[i] = c
            return c
        
        

        return min(dp(0), dp(1))