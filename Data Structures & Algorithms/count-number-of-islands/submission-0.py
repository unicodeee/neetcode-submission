class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        res = 0

        R, C = len(grid), len(grid[0])

        directions = [(-1, 0), (1, 0), (0, 1), (0, -1)]

        def dfs(r, c):
            out_of_bound = r < 0 or r >= R or c < 0 or c >= C
            if  out_of_bound or grid[r][c] == "0":
                return
            if grid[r][c] == "1":
                grid[r][c] = "0"
                for dx, dy in directions:
                    dfs(r + dx, c + dy)
            


        
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == "1": 

                    print(r, c, grid[r][c] )

                    res += 1
                    dfs(r, c)
        
        return res
            
            

            