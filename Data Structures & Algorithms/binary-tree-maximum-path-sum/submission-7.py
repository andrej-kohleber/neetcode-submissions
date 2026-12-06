# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        self.res = root.val

        def dfs(node: Optional[TreeNode]) -> int:
            if not node:
                return 0

            left = max(dfs(node.left), 0)
            right = max(dfs(node.right), 0)
            
            self.res = max(self.res, node.val + left + right)
                    
            return max(node.val + left, node.val + right)
            
        dfs(root)
            
        return self.res


        