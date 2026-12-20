class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        

        # [1,3,4,0,4]

        # [1,3,4,0-f-,4-f-0]
        # [1,3,4,0-T-,4-T-sell], 

        memo = {}

        N = len(prices)
        
        def max_price(i, has_coin):

            if (i, has_coin) in memo: return memo[(i, has_coin)]
            
            if i >= N: 
                memo[(i, has_coin)] = 0
                return memo[(i, has_coin)]
            
            if not has_coin:
                if i == N - 1:
                    memo[(i, has_coin)] = 0
                else:
                    memo[(i, has_coin)] = max(-prices[i] + max_price(i + 1, True), max_price(i + 1, False))
            else:
                if i == N - 1:
                    memo[(i, has_coin)] = prices[i]
                else:
                    memo[(i, has_coin)] = max(prices[i] + max_price(i + 2, False), max_price(i + 1, True))
            
            return memo[(i, has_coin)]

        max_price(0, False)
        return memo[(0, False)]


            
            
            
        