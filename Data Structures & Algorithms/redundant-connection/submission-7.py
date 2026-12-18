class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        

        rank = [1] * (len(edges) + 1)

        

        par = [i for i in range(len(edges) + 1)]

        # 
        # union find: --> to check if node 4 is the same group of node 2
        

        def check(n1):
            if n1 == par[n1]:
                return n1
            if par[par[n1]]:
                par[n1] = par[par[n1]]
            return check(par[n1])

        for node1, node2 in edges:

            root1, root2 = check(node1), check(node2)
            if root1 == root2:
                return [node1, node2]

            

            if rank[root1] >= rank[root2]: 
                par[root2] = root1
                rank[root1] += rank[root2]
             

            else: 
                par[root1] = root2
                rank[root2] += rank[root1]
            



