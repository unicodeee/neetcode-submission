class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        
        from collections import defaultdict
        memo = defaultdict(int)

        res = 0



        def dfs(i, amt):
            if amt > amount or i == len(coins): return 0
            if amt == amount: 
                return 1
            
            if (i, amt) in memo:
                return memo[(i, amt)]

        

            total = 0
            for j in range(i, len(coins)):
                total += dfs(j, amt + coins[j])

            memo[(i, amt)] = total
            return total

  
        return dfs(0, 0)