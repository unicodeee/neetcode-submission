# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        from collections import deque
        
        q = deque()
        

        q.append(root)
        if not root: return None
        while q:
            node = q.popleft()
            if (node.right and node.left) is None:
                pass
            tempt = node.left
            node.left = node.right
            node.right = tempt

            if node.right: q.appendleft(node.right)
            if node.left: q.appendleft(node.left)

        
        return root