class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        dp = [[0] * (amount + 1) for _ in range(len(coins))]

        for r in range(len(coins)):
            for c in range(amount + 1):
                if c == 0 :
                    dp[r][c] = 1
                    continue
                
                
                top, left = 0, 0
                if r - 1 >= 0:
                    top = dp[r - 1][c]
                if c - coins[r] >= 0:
                    left = dp[r][c - coins[r]]
                
                dp[r][c] = top + left
        
        print(dp)
        return dp[len(coins) - 1][amount]




