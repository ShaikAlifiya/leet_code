# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxDepth(self, root: TreeNode | None) -> int:
        if not root:
            return 0
        lHeight=self.maxDepth(root.left)
        RHeight=self.maxDepth(root.right)
        return max(lHeight,RHeight)+1        
        