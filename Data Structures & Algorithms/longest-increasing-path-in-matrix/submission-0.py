class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        
        from collections import defaultdict
        dp = defaultdict(int)
        res = 0

        R, C = len(matrix), len(matrix[0])

        dirs = [(0, 1), (1, 0), (0, -1), (-1, 0)]

        res = 0
        def dfs(i, j):

            

            if (i < 0 or i == R or j < 0 or 
                j == C
            ):
                return 0
            if (i, j) in dp:
                return dp[(i, j)]

            for dx, dy in dirs:
                if i + dx < R and j + dy < C and matrix[i + dx][j + dy] > matrix[i][j]:
                    dp[(i, j)] = max(dp[(i, j)], 1 + dfs(i + dx, j + dy ), 1)

                    

                   
            
            
            dp[(i, j)] = max(dp[(i, j)], 1)
            nonlocal res
            res = max(res, dp[(i, j)])
            return dp[(i, j)]
            
        

        for i in range(len(matrix)):
            for j in range(len(matrix[0])):
                dfs(i, j)
        # dfs(0, 0)
        return res
                
        
        
            

            