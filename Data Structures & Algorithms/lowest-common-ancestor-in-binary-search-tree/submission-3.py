# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        if not root or not p or not q:
            return None
        
        smaller, bigger = sorted([p.val, q.val])
        out = None
        def dfs(node):
            nonlocal out
            if out or not node:
                return
            
            if smaller <= node.val <= bigger:
                out = node
                return
            if node.left and node.val > bigger:
                dfs(node.left)
            if node.right and node.val < smaller:
                dfs(node.right)
        
        dfs(root)
        return out