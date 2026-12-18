# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        queue = deque()
        result = []
        if root:
            queue.append(root)
        
        level = 0
        while len(queue) > 0:
            print("level: ", level)
            tempt = []
            for i in range(len(queue)):
                

                curr = queue.popleft()
                tempt.append(curr.val)

                print(curr.val)
                if curr.left:
                    queue.append(curr.left)
                if curr.right:
                    queue.append(curr.right)
            level += 1
            # for i in range(len(queue)):
            result.append(tempt)
        return result