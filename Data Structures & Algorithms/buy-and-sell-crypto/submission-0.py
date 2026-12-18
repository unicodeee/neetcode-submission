class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # [10,1,5,6,7,1]

        # [10,1,5,6,7,1] - prices
        # [7 ,7,7,7,1,0] - sell
        
        # res = 6
        # [-3,6,2,1,-6]




        sell = [0] * len(prices)

        
        for i in range(len(prices) - 1, -1, -1):
            if i == len(prices) - 1:
                # sell[i] = prices[i]
                continue

            print("i: ", i)
            sell[i] = max(prices[i + 1], sell[i + 1])

        print(prices)
        print(sell)
        res = 0

        profit = [- prices[i] + sell[i] for i in range(len(prices))]
        print("profit: ", profit)


        # for i in range(len(prices) - 1):
        #     res = max(res, - prices[i] + sell[i])

        return max(0, max(profit))

            
            