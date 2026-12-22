class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        

        def dfs(i, hascoin):
            if i == len(prices) - 1:
                if hascoin: return prices[i]
                else: return 0

            if hascoin:
                return max(prices[i], dfs(i + 1, True))
            else:
                return max(-prices[i] + dfs(i + 1, True), dfs(i + 1, False))

            # return max(-prices[i] + dfs(i + 1, True), dfs(i + 1, False))
        
        return dfs(0, False)
