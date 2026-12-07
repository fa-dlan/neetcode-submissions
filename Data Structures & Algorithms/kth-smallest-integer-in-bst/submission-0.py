# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        # inorder
        if not root:
            return 0

        out = None
        def r(node):
            nonlocal out, k
            if out or not node:
                return
            r(node.left)
            k -= 1
            if not k:
                out = node.val
                return
            r(node.right)
        
        r(root)

        return out