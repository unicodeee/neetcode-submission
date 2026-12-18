# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


from collections import deque

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        q = deque([])
        q.append(root)
        res = []
        level = 0
        

        while q:
            not_been_found = True
            for i in range(len(q)):
                cur = q.pop()
                

                if cur:
                    if not_been_found:
                        res.append(cur.val)
                        not_been_found = not not_been_found
                    q.appendleft(cur.right)
                    q.appendleft(cur.left)
                
            # if cur: res.append(cur.val)
        return res