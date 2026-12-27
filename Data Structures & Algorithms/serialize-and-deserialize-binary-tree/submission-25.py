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
        return " ".join(res)

        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        
        indata = data.split(" ")
        print(indata)
        i = 0
        root = TreeNode()

        def dfs(node):
            nonlocal i
            if indata[i] == "N":
                i += 1
                return 
            
            val = int(indata[i])
            node.val = val
            i += 1

            node.left = dfs(TreeNode())
            node.right = dfs(TreeNode())

            return node

        return dfs(root)

