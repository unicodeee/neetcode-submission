class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        


        rank = [1] * n

        par = [i for i in range(n)]
        
        
        

        def find(node):
            if par[node] != node:
                par[node] = find(par[node])
            return par[node]

        def union(u, v):
            root1, root2 = find(u), find(v)
            
            if root1 == root2:
                return False


            if rank[root1] >= rank[root2]:
                par[root2] = root1
                rank[root1] += rank[root2]
            else:
                par[root1] = root2
                rank[root2] += rank[root1]

            
            return True
        

        res = n
        

        for a, b in edges:
            if union(a, b):
                res -= 1
            
        return res