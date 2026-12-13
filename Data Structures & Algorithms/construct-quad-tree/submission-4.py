"""
# Definition for a QuadTree node.
class Node:
    def __init__(self, val=False, isLeaf=False, topLeft=None, topRight=None, bottomLeft=None, bottomRight=None):
        self.val = val
        self.isLeaf = isLeaf
        self.topLeft = topLeft
        self.topRight = topRight
        self.bottomLeft = bottomLeft
        self.bottomRight = bottomRight
"""

class Solution:
    def construct(self, grid: List[List[int]]) -> 'Node':

        def dfs(node, st_i, st_j, width):

            if width == 1:
                node.val = grid[st_i][st_j]
                node.isLeaf = True
                return node

            next_width = width // 2

            node.topLeft = dfs(Node(), st_i, st_j, next_width)
            node.topRight = dfs(Node(), st_i , st_j + next_width, next_width)
            node.bottomLeft = dfs(Node(), st_i + next_width, st_j, next_width)
            node.bottomRight = dfs(Node(), st_i + next_width, st_j + next_width, next_width)

#            print(node.topLeft.val, node.topRight.val, node.bottomLeft.val, node.bottomRight.val)
            tmp = node.topLeft.isLeaf and node.topRight.isLeaf and node.bottomLeft.isLeaf and node.bottomRight.isLeaf
            if (tmp and node.topLeft.val == node.topRight.val) and (node.topLeft.val == node.bottomLeft.val) and (node.topLeft.val == node.bottomRight.val):

#                print(node.topLeft.val, node.topRight.val, node.bottomLeft.val, node.bottomRight.val)
                node.isLeaf = True
                node.val = node.topLeft.val
                node.topLeft = None
                node.topRight = None
                node.bottomLeft = None
                node.bottomRight = None
            else:
                node.isLeaf = False

            return node

        root = Node()

        return dfs(root, 0, 0, len(grid[0]))