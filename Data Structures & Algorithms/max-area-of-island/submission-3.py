class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        r, c = len(grid), len(grid[0])
        res = 0
        memo = [[-1] * len(grid[0]) for _ in range(len(grid))]


        def dfs(i, j):

            if i < 0 or i >= r or j < 0 or j >= c:
                return 0
            
            if grid[i][j] == 0:
                return 0
            # grid 1
            if memo[i][j] != -1:
                return 0
            memo[i][j] = 1
            
            
            return (1 + dfs(i + 1, j) 
                      + dfs(i - 1, j) 
                      + dfs(i, j + 1) 
                      + dfs(i, j - 1))

        for i in range(r):
            for j in range(c):
                
                if memo[i][j] == -1 and grid[i][j] == 1:
                    res = max(res, dfs(i, j))
                
    
        
        return res


