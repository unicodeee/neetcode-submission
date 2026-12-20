class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        

        # [1,3,4,0,4]

        # [1,3,4,0-f-,4-f-0]
        # [1,3,4,0-T-,4-T-sell], 

        memo = [[-1] * (len(prices) + 1) for i in range(2)]

        # [[1,3,4,0-f-,4-f-0],
        #  [1,3,4,0-T-,4-T-sell],]

        #  [0/1][i]. # 0 - False, hascoin.     -   1 - True, not hascoin, 

        

        # memo[has_coin][i]

        N = len(prices)
        
        def max_price(i, has_coin):

            if memo[has_coin][i] > 0: return memo[has_coin][i]
            
            if i >= N: 
                memo[has_coin][i] = 0
                return memo[has_coin][i]
            
            if not has_coin:
                if i == N - 1:
                    memo[has_coin][i] = 0
                else:
                    memo[has_coin][i] = max(-prices[i] + max_price(i + 1, True), max_price(i + 1, False))
            else:
                if i == N - 1:
                    memo[has_coin][i] = prices[i]
                else:
                    memo[has_coin][i] = max(prices[i] + max_price(i + 2, False), max_price(i + 1, True))
            
            return memo[has_coin][i]

        max_price(0, False)

        print(memo)
        return memo[0][0]


            
            
            
        