class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        

        R, C = len(matrix), len(matrix[0])
        res = []


# sR, sC.          sR , eC

# eR, sC              eR, eC

        def spiral(sR, sC, eR, eC):

            if sR >= R / 2 or sC >= C / 2 or (sR > eR or sC > eC):
                return

       

            for c in range(sC, eC):
                if matrix[sR][c] != -9999:
                    res.append(matrix[sR][c])
                    matrix[sR][c] = -9999
            
            for r in range(sR, eR):
                print(r, eC)
                if matrix[r][eC - 1] != -9999:
                    res.append(matrix[r][eC - 1])
                    matrix[r][eC - 1] = -9999
            
            for c in range(eC - 1, sC - 1, -1):
                if matrix[eR - 1][c] != -9999:
                    res.append(matrix[eR - 1][c])
                    matrix[eR - 1][c] = -9999
            
            for r in range(eR - 1 , sR - 1, -1):
                if matrix[r][sC] != -9999:
                    res.append(matrix[r][sC])
                    matrix[r][sC] = -9999

            return spiral(sR + 1, sC + 1, eR - 1, eC - 1)

        spiral(0, 0, R, C)
        return res


# 1,1,1,1,1,1,1,1,1,1
# 1,1,1,1,1,1,1,1,1,1
# 1,1,1,1,1,1,1,1,1,1
# 1,1,1,1,1,1,1,1,1,1
# 1,1,1,1,1,1,1,1,1,1
# 1,1,1,1,1,1,1,1,1,1


# 1,1,1,1,1,1,1,1,1,1
# 1,1,1,1,1,1,1,1,1,1
# 1,1,1,1,1,1,1,1,1,1


# 1,1,1
# 1,1,1
# 1,1,1
# 1,1,1,1,
# 1,1,1,1,
# 1,1,1,1,


# startR, startCol

# endRow, endCol

# when to stop