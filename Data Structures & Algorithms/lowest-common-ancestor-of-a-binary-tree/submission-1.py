# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        # node == p or q
        # node is lca
        # left, right == p or q, node is lca

        def dfs(node):
            if not node:
                return
#            print(node.val, p.val, q.val)
            if node.val in (p.val, q.val):
                return node

            left = dfs(node.left)
            right = dfs(node.right)

            if left and right and left.val in (p.val, q.val) and right.val in (p.val, q.val):
#                print("left, right = ", left.val, right.val)
                return node

            return left if left else right


        return dfs(root)
