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
                maxD = max(maxD, depth)
                return
            dfs(root.left, depth+1)
            dfs(root.right, depth+1)
            print(maxD)
            return maxD
        return dfs(root, 0)
