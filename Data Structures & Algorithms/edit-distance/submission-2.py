class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        
        
        dp = {}
        R, C = len(word2), len(word1)

        dp[(R, C)] = 1

        for c in range(len(word1) -1, -1, -1):
            dp[(R, c)] = 1 + dp[(R, c + 1)]

        for r in range(len(word2) -1, -1, -1):
            dp[(r, C)] = 1 + dp[(r + 1, C)]

        def dfs(r, c):
            

            if (r, c) in dp:
                return dp[(r, c)]


            if word1[c] == word2[r]:
                dp[(r, c)] = dfs(r + 1, c + 1)
                
                
            else: dp[(r, c)] = 1 + min(dfs(r + 1, c + 1), dfs(r, c + 1), dfs(r + 1, c))

            return dp[(r, c)] 

        return dfs(0, 0) -1