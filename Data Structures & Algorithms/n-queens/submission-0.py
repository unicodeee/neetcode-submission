class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        

        COL, pD, nD = set(), set(), set()


        res = []
        board = [["."] * n for i in range(n)]
        

        def backtrack(row, col):
            

            if row == n:

                board_copy = ["".join(row) for row in board]
                res.append(board_copy)
                return

            if col >= n:  return
        
            if (row + col in pD) or (row - col in nD) or (col in COL): 
                backtrack(row, col + 1)
                return


            pD.add(row + col)
            nD.add(row - col)
            COL.add(col)

            board[row][col] = 'Q'

            backtrack(row+1, 0)

            pD.remove(row + col)
            nD.remove(row - col)
            COL.remove(col)

            board[row][col] = '.'

            backtrack(row, col + 1)

            

        # for i in range(n): # row
        backtrack(0, 0)
        

        return res

        