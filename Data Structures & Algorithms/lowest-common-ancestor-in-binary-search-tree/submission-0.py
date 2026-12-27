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
        
        out = None
        def r(node):
            nonlocal out
            if out:
                return True, True

            if not node:
                return False, False
            found_p , found_q = False, False
            if node == p:
                found_p = True
            if node == q:
                found_q = True
            
            # quick exit
            if not out and found_p and found_q:
                out = node
                return True, True

            left_found_p, left_found_q = False, False
            if node.left:
                left_found_p, left_found_q = r(node.left)
            right_found_p, right_found_q = False, False
            if node.right:
                right_found_p, right_found_q = r(node.right)

            if not found_p:
                found_p = left_found_p or right_found_p
            if not found_q:
                found_q = left_found_q or right_found_q

            # exit
            if not out and found_p and found_q:
                out = node
                return True, True
            
            return found_p, found_q
        
        r(root)
        return out