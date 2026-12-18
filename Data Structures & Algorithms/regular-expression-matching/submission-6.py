class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        

        cache = {}

        def dfs(i, j):

            if i == len(s) and j == len(p):
                return True
            
            if j == len(p): return False


            if i == len(s):
                # c -> false
                # . -> false
                # c* -> dfs(i, j + 2)
                if j < len(p):
                    return dfs(i, j + 2)

            
                
            # cache


            if (i, j) in cache:
                return cache[(i, j)]


            print(i, j)

            if j + 1 < len(p) and p[j + 1] == "*":
                # compare:
                    # match:
                

                t = dfs(i, j + 2)
                k = False
                
                if i < len(s) and j < len(p) and (p[j] == "." or s[i] == p[j]):
                    k = dfs(i + 1, j)

                print("t, k", t, k, i, j + 2, i + 1, j, i, j)
                
                cache[(i, j)] = t or k


            elif i < len(s) and j < len(p) and (p[j] == "." or s[i] == p[j]):
                cache[(i, j)] = dfs(i + 1, j + 1) 
            else: 
                cache[(i, j)] = False

            return cache[(i, j)]
            
        return dfs(0, 0)

            
            
            

            
            
                
            
        

        


# x x y z -> false
# .*z







# # if first char match --> ? the rest match?


# a* --> aaaaaaaaa

# .* --> ........
#     --> abcskakjhl












#         aab
#         a*

#         aaa
#         a*

#         ""
#         a* -> ""
        
#         abc
#         .*

        
        
        