class Solution:
    def numDecodings(self, s: str) -> int:
        
        

        mem = {}

        
        def dfs(i):
            
            if i >= len(s):
                return 1

            if s[i] == "0":
                return 0

            

            if i not in mem:
                res = 0
                if i < len(s) - 1:
                    if (s[i] == '1' or 
                    (s[i] == '2' and s[i + 1] < '7')):
                        
                        res += dfs(i+2)

                mem[i] = dfs(i+1) + res
            return mem[i]
            


        return dfs(0)
            


        
        

