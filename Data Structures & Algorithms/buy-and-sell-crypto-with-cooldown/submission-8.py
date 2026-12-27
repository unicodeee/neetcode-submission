class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        

        
        N = len(prices)

        res = [[0] * (N+1) for _ in range(2)]
        
        
        res[1][N-1] = prices[-1]
        
       

        for i in range(N - 2,-1, -1):
            res[0][i] = max(res[0][i+1], -prices[i] + res[1][i+1] )
            res[1][i] = max(prices[i] + res[0][i + 2], res[1][i + 1] )
        


        return res[0][0]

        
        


    #         [1,3,4,0,4]
    #  buy    [1,3,4,0,-4] 
    #  sell   [1,3,4,0,4]

    #     return dfs(0, False)