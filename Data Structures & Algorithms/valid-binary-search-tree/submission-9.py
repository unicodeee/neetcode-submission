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
        # if not root: return True
        while q:
            
            for i in range(len(q)):
                node, interval = q.popleft()
                if not (interval[0] < node.val < interval[1]): # valid
                    return False
                
                if node.left: q.append((node.left, [interval[0], node.val])) 
                if node.right: q.append((node.right, [node.val, interval[1]]))

        return True