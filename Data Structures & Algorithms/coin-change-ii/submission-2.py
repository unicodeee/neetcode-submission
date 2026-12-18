class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        
        from collections import defaultdict

        memo = defaultdict(int) #0

        

        def dfs(i, amt):

            if amt > amount or i == len(coins): return 0
            if amt == amount: return 1

            if (i, amt) in memo: return memo[(i, amt)]

            
            for j in range(i, len(coins)):
                memo[(i, amt)] += dfs(j, amt + coins[j])
            
            return memo[(i, amt)]

        return dfs(0, 0)
        


        