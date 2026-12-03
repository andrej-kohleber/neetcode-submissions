# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        idx = {}
        for i, v in enumerate(inorder):
            idx[v] = i
        
        def build(pre_l, pre_r, in_l, in_r) -> Optional[TreeNode]:
            if pre_l > pre_r:
                return None
            
            root = TreeNode(preorder[pre_l])

            k = idx[root.val]
            left_size = k - in_l

            root.left = build(pre_l + 1, pre_l + left_size, in_l, k - 1)
            root.right = build(pre_l + left_size + 1, pre_r, k + 1, in_r)

            return root
        
        return build(0, len(preorder) - 1, 0, len(inorder) - 1)
        
        