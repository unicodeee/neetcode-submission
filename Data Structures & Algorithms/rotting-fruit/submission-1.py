class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        from collections import deque

        q = deque()

        directions = [[0, 1], [1, 0], [0, -1], [-1, 0] ]


        ROWS, COLS = len(grid), len(grid[0])

        fresh = 0

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1:
                    fresh += 1
                if grid[r][c] == 2:
                    q.append((r, c))
        
        count = 0
        while q and fresh > 0:
            
            for _ in range(len(q)):
                r, c = q.popleft()
                for dx, dy in directions:
                    if (r + dx < ROWS and r + dx >= 0 and  
                    c + dy < COLS and c + dy >= 0):
                        if grid[r + dx][c + dy] == 1: 
                            grid[r + dx][c + dy] = 2
                        
                            fresh -= 1
                            q.append((r + dx, c + dy))
            count += 1
        

        return (-1 if fresh > 0 else count)
                    
    