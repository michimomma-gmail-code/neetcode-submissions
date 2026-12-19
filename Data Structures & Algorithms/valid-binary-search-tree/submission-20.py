# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        
        def dfs(node, lb, ub):
            if not node:
                return True

            if node.val <= lb:
                return False
            if node.val >= ub:
                return False

            if node.left:
                if not dfs(node.left, lb, node.val):
                    return False
            
            if node.right:
                if not dfs(node.right, node.val, ub):
                    return False

            return True

        return dfs(root, -float("inf"), float("inf"))