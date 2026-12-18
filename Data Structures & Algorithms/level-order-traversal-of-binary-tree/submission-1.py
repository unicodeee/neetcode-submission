# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        q = deque()

        q.append(root)

        level = 0
        result = []
        while len(q) > 0:
            tempt = []
            for i in range(len(q)):
                cur = q.popleft()
                if cur: 
                    tempt.append(cur.val)
          
                    q.append(cur.left)
          
                    q.append(cur.right)

            if tempt: result.append(tempt)

        return result
        