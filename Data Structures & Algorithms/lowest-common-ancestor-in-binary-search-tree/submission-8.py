# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        smaller, bigger = sorted([p.val, q.val])
        while root:
            if smaller <= root.val <= bigger:
                return root
            elif root.val > bigger:
                root = root.left
            else:
                root = root.right