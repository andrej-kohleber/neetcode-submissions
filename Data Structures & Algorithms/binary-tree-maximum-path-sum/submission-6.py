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

            max_left = max(dfs(node.left), 0)
            max_right = max(dfs(node.right), 0)
            max_sum = node.val + max(max_left, 0) + max(max_right, 0)

            self.res = max(self.res, max_sum)
            print(self.res)
                      
            return max(node.val + max_left, node.val + max_right)
            
        dfs(root)
        
        return self.res


        