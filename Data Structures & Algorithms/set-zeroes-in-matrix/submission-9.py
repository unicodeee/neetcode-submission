from typing import List

class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        R, C = len(matrix), len(matrix[0])

        # Flags for first row and first col
        firstRowZero = any(matrix[0][c] == 0 for c in range(C))
        firstColZero = any(matrix[r][0] == 0 for r in range(R))

        # Use first row/col as markers
        for r in range(1, R):
            for c in range(1, C):
                if matrix[r][c] == 0:
                    matrix[r][0] = 0
                    matrix[0][c] = 0

        # Zero out cells based on markers
        for r in range(1, R):
            if matrix[r][0] == 0:
                for c in range(C):
                    matrix[r][c] = 0

        for c in range(1, C):
            if matrix[0][c] == 0:
                for r in range(R):
                    matrix[r][c] = 0

        # Handle first row
        if firstRowZero:
            for c in range(C):
                matrix[0][c] = 0

        # Handle first column
        if firstColZero:
            for r in range(R):
                matrix[r][0] = 0
