class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        res = []

        paci = set()
        atlan = set()
        

        ROWS, COLS = len(heights), len(heights[0])
        

        import collections

        

        # q = collections.deque()

        # for i in range(COLS):
        #     q.append([0, i])
            
        # for i in range(ROWS):
        #     q.append([i, 0])



        directions = [[0, 1], [1, 0], [0, -1], [-1, 0]]

        def dfs(i, j, prev: int, bucket):
            if i < 0 or i >= ROWS or j < 0 or j >= COLS or (i, j ) in bucket:
                return

            curr = heights[i][j]

            if curr < prev: return
            if curr >= prev and (i, j) not in bucket:
                bucket.add((i, j))
            for x, y in directions:
            
                dfs(i + x, j + y, curr, bucket)
        

        for i in range(COLS):
            dfs(0, i, heights[0][i], paci)

        for i in range(ROWS):
            dfs(i, 0, heights[i][0], paci)
        
    

        for j in range(COLS):
            dfs(ROWS - 1, j, heights[ROWS - 1][j], atlan)
            
        for i in range(ROWS):
            dfs(i, COLS - 1, heights[i][COLS - 1], atlan)
            


        

        for each in paci:
            if each in atlan:
                res.append([each[0], each[1]])   


        return res          