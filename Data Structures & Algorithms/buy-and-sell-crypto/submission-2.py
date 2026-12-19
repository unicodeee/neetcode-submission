class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # [10,1,5,6,7,1] -- prices

        # [0,0,0,0,0,0] -- profit

      


        profit = [0] * len(prices)

        h = prices[-1]

        

      

        for i in range(len(prices) -1, -1, -1):

            if i == len(prices) -1: continue
            
            profit[i] = max(h - prices[i], profit[i + 1])
            h = max(h, prices[i])
        
        print(profit)
        return profit[0]


        