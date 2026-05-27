# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        def dfs(node, i, stack):
            if not node: 
                return
            dfs(node.left, i, stack)
            stack.append(node.val)
            dfs(node.right, i, stack)
            return stack

        res = dfs(root, k, [])
        return res[k-1]