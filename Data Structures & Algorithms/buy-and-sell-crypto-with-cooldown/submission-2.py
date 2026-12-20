class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        # [1,3,4,0,4] - prices


        # buy, 
            # sell [ + 1, ..] (profit = sell in [ + 1, ..a] - current buy price,
            #                      max profit in [a + 1, ..]  )



        # not buy, [+ 1, ..]

        mem = {}

        

        N = len(prices)
        

        mem[(N, False)] = 0
        mem[(N, True)] = 0
        mem[(N - 1, True)] = prices[N - 1]
        mem[(N - 1, False)] = 0




        def max_price(i, has_coin):

            if (i, has_coin) in mem: return mem[(i, has_coin)]
            
            if not has_coin:
                if i >= N - 1:
                    mem[(i, has_coin)] = 0
                    return mem[(i, has_coin)]

                    # mem[(i, not has_coin)] = 0
                else:
                    # mem[(i, not has_coin)] = max(mem[(i+1, not has_coin)], -prices[i] + mem[(i + 1, has_coin)])
                    

                    mem[(i, has_coin)] = max(max_price(i + 1, False), -prices[i] + max_price(i + 1, True))
                    return mem[(i, has_coin)]
                    # return max(max_price(i + 1, False), -prices[i] + max_price(i + 1, True))
                    

            if has_coin:
                if i == N - 1:
                    mem[(i, has_coin)] = prices[i]
                    # return prices[i]
                elif i > N - 1: 
                    mem[(i, has_coin)] = 0
                    # return 0
                else:

                    mem[(i, has_coin)] = max(max_price(i + 1, True), prices[i] + max_price(i + 2, False))
                    # return max(max_price(i + 1, True), prices[i] + max_price(i + 2, False))
                return mem[(i, has_coin)]
                
                
        

        return max_price(0, False)

        
        