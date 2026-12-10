# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        return self.height(root) != -1
        
    def height(self, root):
        if root is None: 
            return 0
        left_h = self.height(root.left)
        right_h = self.height(root.right)
        if abs(left_h - right_h) > 1 or min(right_h, left_h) == -1:
            return -1
        return 1 + max(right_h, left_h)
        

