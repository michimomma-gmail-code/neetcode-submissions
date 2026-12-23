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
        n = len(grid)
        # (0, 0), (0, n2)
        # (n2, 0), (n2, n2)

        def dfs(i, j, w):

            if w == 1:
                return Node(val = grid[i][j], isLeaf = True)

            topleft = dfs(i, j, w // 2)
            topright = dfs(i, j + w //2, w // 2)
            bottomleft = dfs(i + w // 2, j, w // 2)
            bottomright = dfs(i + w //2, j + w // 2, w // 2)

            t = topleft.isLeaf and topright.isLeaf and bottomleft.isLeaf and bottomright.isLeaf
            if t and topleft.val == topright.val and topleft.val == bottomleft.val and topleft.val == bottomright.val:
                return Node(val = topleft.val, isLeaf = True)
            else:
                return Node(val = 1, isLeaf = False, topLeft = topleft, topRight = topright, bottomLeft = bottomleft, bottomRight = bottomright)


        root = dfs(0, 0, n)
        return root