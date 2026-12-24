class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        N = len(prices)
        # sell = [0] * N

        sell = 0
        res = 0

        sell_plus_1 = prices[N - 1]
        
        for i in range(N -1, -1, -1):
            if i == N -1:
                sell = prices[i]
                continue
            else: sell = max(prices[i], sell_plus_1)
            res = max(res, - prices[i] + sell)
            sell_plus_1 =  sell

        
        return res

            