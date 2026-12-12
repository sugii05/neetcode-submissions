# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]):
        if root == None:
            return None

        self.invertTree(root)
        return root 


        if root.left != None:
            self.flip(root.left)
        if root.right != None:
            self.flip(root.right)


        
