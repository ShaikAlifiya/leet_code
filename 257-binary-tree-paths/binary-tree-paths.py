# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def binaryTreePaths(self, root: TreeNode | None) -> list[str]:
        res=[]
        def inorder(root,path):
            if not root:
                return []
            if root.left is None and root.right is None:
                res.append(path+str(root.val))
            inorder(root.left,path+str(root.val)+"->")
            inorder(root.right,path+str(root.val)+"->")
        inorder(root,"") 
        return res             
        