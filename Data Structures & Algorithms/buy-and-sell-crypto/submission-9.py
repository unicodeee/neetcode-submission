class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        if not prices:
            return 0
            
        res = 0
        max_sell = prices[-1]
        
        for i in range(len(prices) - 2, -1, -1):
            max_sell = max(max_sell, prices[i])
            res = max(res, max_sell - prices[i])
            
        return res
