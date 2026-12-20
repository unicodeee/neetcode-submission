class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        

        
        next1_buy = 0
        next1_sell = 0
        next2_buy = 0
        
        N = len(prices)

        for i in range(N - 1, -1, -1):
            curr_price = prices[i]

            curr_buy = max(next1_buy, -curr_price + next1_sell)
            curr_sell = max(curr_price + next2_buy, next1_sell)


            next2_buy = next1_buy
            next1_buy = curr_buy
            next1_sell = curr_sell
        

        return next1_buy
            