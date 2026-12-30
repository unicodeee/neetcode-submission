"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':

        if not head: 
            return None
        res = Node(head.val)

        mp = {}

        def dfs(node):

        
            
            if node in mp:
                return mp[node]
            tempt = Node(node.val)
            mp[node] = tempt
            


            tempt.next = dfs(node.next) if node.next else None
            tempt.random = dfs(node.random) if node.random else None

            return tempt

        return dfs(head)

            


        

        
        



        return res
