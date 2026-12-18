class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:

        def reverse(m: List[List[int]]) -> None: 
            n = len(m)
            for i in range(n // 2):
                m[i], m[n - 1 - i] = m[n - 1 - i], m[i]
            
        # matrix.reverse()

        reverse(matrix)

        L = len(matrix)

        
        for row in range(len(matrix)):
            for col in range(row + 1, L): # row = start index
                matrix[row][col], matrix[col][row] = matrix[col][row], matrix[row][col]
        
        

   

        