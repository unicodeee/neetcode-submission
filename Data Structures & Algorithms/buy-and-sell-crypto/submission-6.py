class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        N = len(prices)
        sell = [0] * N
        res = 0
        
        for i in range(N -1, -1, -1):
            if i == N -1:
                sell[i] = prices[i]
                continue
            sell[i] = max(prices[i], sell[i + 1])
            res = max(res, - prices[i] + sell[i])

        return res

            