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
            return

        dfs(root)
        return " ".join(res)
#        print(self.encoded)

    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        indata = data.split(" ")
        index = 0
        def dfs():
            nonlocal index

            if indata[index] == "N":
                index += 1
                return

            val = indata[index]
            node = TreeNode(int(val))
            index += 1
            node.left = dfs()
            node.right = dfs()

            return node

        root = dfs()
        return root



