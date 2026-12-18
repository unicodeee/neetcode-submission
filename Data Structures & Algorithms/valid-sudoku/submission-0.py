class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        
        from collections import defaultdict

        
        
        row = defaultdict(set)
        col = defaultdict(set)
        sq = defaultdict(set)

        for r, row_array in enumerate(board):
            for c, num in enumerate(row_array):
                

                if num == ".": continue
                
                if r in row and num in row[r] :
                    return False
                if c in col and num in col[c] :
                    return False
                sq_index = (r // 3, c // 3)
                if sq_index in sq and num in sq[sq_index]:
                    return False
                
                row[r].add(num)
                col[c].add(num)
                sq[sq_index].add(num)

                
        return True
            

        


        