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

        def dfs(point, width):

            if width == 1:
                node = Node(grid[point[0]][point[1]])
                node.isLeaf = 1
                return node

            next_w = width // 2
            topLeft = dfs(point, next_w)
            topRight = dfs((point[0], point[1] + next_w), next_w)
            bottomLeft = dfs((point[0] + next_w, point[1]), next_w)
            bottomRight = dfs((point[0] + next_w, point[1] + next_w), next_w)

            isLeaf = (topLeft.isLeaf and topRight.isLeaf and bottomLeft.isLeaf and bottomRight.isLeaf)
            eqVal = (topLeft.val == topRight.val == bottomLeft.val == bottomRight.val)
            if isLeaf and eqVal:
                node = Node(topLeft.val, True)
                return node

            node = Node(0, False, topLeft, topRight, bottomLeft, bottomRight)
            return node


        root = dfs((0,0), n)

        return root


            
