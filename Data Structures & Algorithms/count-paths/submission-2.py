class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        mx = [[0] * n for _ in range(m)]

        mx[0][0] = 1

        for r in range(m):
            for c in range(n):
                if r == 0 and c == 0: continue # skip initial cell
                mx[r][c] += mx[r - 1][c] + mx[r][c - 1]
        
        print(mx)
        return mx[r][c]