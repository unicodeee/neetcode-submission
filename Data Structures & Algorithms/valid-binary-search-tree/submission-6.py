# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        
        q = collections.deque()
        
        q.append((root, [-float('inf'), float('inf')]))
        
        while q:

            for i in range(len(q)):
                node, interval = q.pop()

                notValid = not (interval[0] < node.val and node.val < interval[1])
                if notValid: return False

                if node.left: q.append((node.left, [interval[0], node.val]))
                if node.right: q.append((node.right, [node.val, interval[1]]))
        return True
        
            