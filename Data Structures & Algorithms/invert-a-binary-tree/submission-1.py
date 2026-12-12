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

        self.flip(root)
        return root 
    def flip(self, node):
        if node.right == None and node.left == None:
            return 
        if node.right == None:
            self.flip(node.left)
        if node.left == None:
            self.flip(node.right)

        intermediate = node.right
        node.right = node.left 
        node.left = intermediate

        self.flip(node.left)
        self.flip(node.right)


        
