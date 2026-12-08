# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        out = []

        def dfs(node: Optional[TreeNode]) -> None:
            if node is None: 
                out.append("#")
                return
        
            out.append(str(node.val))
            dfs(node.left)
            dfs(node.right)
            return                            

        dfs(root)

        return ",".join(out)
        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        tokens = iter(data.split(","))
        def dfs():
            val = next(tokens)
            if val == "#":
                return None
            node = TreeNode(val)
            node.left = dfs()
            node.right = dfs()
            return node

        return dfs()
