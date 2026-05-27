# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0
        maxD = 0
        def dfs(root, depth):
            nonlocal maxD
            if not root: 
                # when right or left node is null, we update max depth
                maxD = max(maxD, depth)
                return
            # explore left tree fully, then right
            dfs(root.left, depth+1)
            dfs(root.right, depth+1)
            return maxD
        return dfs(root, 0)
