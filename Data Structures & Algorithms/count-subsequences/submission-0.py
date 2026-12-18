class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        
        # dp = [[0] * (len(s) + 1) for _ in range(len(t) + 1)]

        dp = {}
    

        R, C = len(t), len(s)

        

        

        def dfs(r, c):

            
            if r == R: return 1
            if c == C: return 0

            if (r, c) in dp:
                return dp[(r, c)]
            

            if s[c] == t[r]:
                dp[(r, c)] = dfs(r + 1, c + 1) + dfs(r, c + 1)
            else: 
                dp[(r, c)] = dfs(r, c + 1)
            
            return dp[(r, c)]
        
        return dfs(0, 0)


        

        