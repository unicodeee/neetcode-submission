class Solution:
    def isPali(self, s, l, r):
        while l < r:
            if s[l] != s[r]:
                return False
            l, r = l + 1, r - 1
        return True
            
    def partition(self, s: str) -> List[List[str]]:
        
    
        res = []
        n = len(s)

        def dfs(sub, i):
            if (i == n):
                res.append(sub.copy())
                return

            
            for j in range(i, n):
                if self.isPali(s, i, j):
                    sub.append(s[i:j+1])
                    dfs(sub, j + 1)
                    sub.pop()
                    
                                                        


        dfs([], 0)                                                                                                                                                                                                                                           
        return res
            
