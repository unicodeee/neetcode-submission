class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        
        R = set()
        C = set()
        pD = set()
        nD = set()

        board = ["." * n for i in range(n)]

        tempt = "." * n
        res = []

        
        # 00 01 02
        # 10 11 12
        # 20 21 22


        def backtrack(r):

            if r >= n:
                res.append(board.copy())
                return
            


            for c in range(n):
                if (r in R or c in C or r - c in pD or r + c in nD):
                    continue

                # place a queen
                board[r] = board[r][:c] + 'Q' +  board[r][c + 1:n]
                R.add(r)
                C.add(c)
                pD.add(r - c)
                nD.add(r + c)

                    # add to set r, c , d
                
                # bt(r + 1, all columns)

                
                backtrack(r + 1)

                # remove Q
                board[r] = tempt[::]
                    # take out
                R.remove(r)
                C.remove(c)
                pD.remove(r - c)
                nD.remove(r + c)
            return 

        # for i in range(n):
        backtrack(0)

        return res