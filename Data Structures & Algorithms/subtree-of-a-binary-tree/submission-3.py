# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if not root:
            return False
        # Check if the current tree rooted at `root` is the same as `subRoot`
        if self.sameTree(root, subRoot):
            return True
        # Recursively check if `subRoot` is a subtree of the left or right child of `root`
        return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)
    
    def sameTree(self, root1: Optional[TreeNode], root2: Optional[TreeNode]) -> bool:
        # If both trees are empty, they are the same
        if not root1 and not root2:
            return True
        # If one is empty and the other is not, they are not the same
        if not root1 or not root2:
            return False
        # Check if the current nodes are the same and recurse for left and right subtrees
        return (root1.val == root2.val and 
                self.sameTree(root1.left, root2.left) and 
                self.sameTree(root1.right, root2.right))
