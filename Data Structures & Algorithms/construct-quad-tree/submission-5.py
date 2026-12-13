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

        def dfs(st_i, st_j, width):

            if width == 1:
                # node.val = grid[st_i][st_j]
                # node.isLeaf = True
                return Node(val = grid[st_i][st_j], isLeaf = True)

            next_width = width // 2

            topLeft = dfs(st_i, st_j, next_width)
            topRight = dfs(st_i , st_j + next_width, next_width)
            bottomLeft = dfs(st_i + next_width, st_j, next_width)
            bottomRight = dfs(st_i + next_width, st_j + next_width, next_width)

#            print(node.topLeft.val, node.topRight.val, node.bottomLeft.val, node.bottomRight.val)
            tmp = topLeft.isLeaf and topRight.isLeaf and bottomLeft.isLeaf and bottomRight.isLeaf
            if (tmp and topLeft.val == topRight.val) and (topLeft.val == bottomLeft.val) and (topLeft.val == bottomRight.val):
                return Node(val = topLeft.val, isLeaf = True )

            return Node(val=False, isLeaf=False, topLeft=topLeft, topRight=topRight, bottomLeft=bottomLeft, bottomRight = bottomRight)


        return dfs(0, 0, len(grid[0]))