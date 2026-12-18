class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        


        memo = {}

        

        def dfs(r, c):
            if r == len(text1) or c == len(text2): 
                return 0
            
            if (r, c) in memo: 
                return memo[(r, c)]
           
            
            if text1[r] == text2[c]:
                memo[(r, c)] = 1 + dfs(r + 1, c + 1)
                return memo[(r, c)]
            
            memo[(r, c)] = max(dfs(r + 1, c), dfs(r, c + 1))
            return memo[(r, c)]
        
        dfs(0, 0)
        return memo[(0, 0)]

        

        