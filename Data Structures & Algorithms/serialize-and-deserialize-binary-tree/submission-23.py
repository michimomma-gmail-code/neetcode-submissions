# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:

        res = []
        def dfs(node):
            if not node:
                res.append("N")
                return
            res.append(str(node.val))
            dfs(node.left)
            dfs(node.right)

        dfs(root)
#        print(" ".join(res))
        return " ".join(res)
        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:

        data = data.split(" ")
#        print(data)

        index = 0
        def dfs():
            nonlocal index
            if index >= len(data):
                return 

            if data[index] == "N":
                return None

            node = TreeNode(int(data[index]))
            index += 1
            node.left = dfs()
            index += 1
            node.right = dfs()
            return node

        return dfs()