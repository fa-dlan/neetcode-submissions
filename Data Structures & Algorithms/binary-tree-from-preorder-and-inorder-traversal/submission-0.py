class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        if not preorder or not inorder:
            return None
        
        root = TreeNode(preorder[0])
        if len(preorder) == 1:
            return root

        pre = {val: i for i, val in enumerate(preorder)}
        ino = {val: i for i, val in enumerate(inorder)}
        
        def build_left(root_val, lo, hi):
            pre_root_i = pre[root_val]
            ino_root_i = ino[root_val]

            if ino_root_i == lo:
                return None
            cur_val = preorder[pre_root_i + 1]
            new_root = TreeNode(cur_val)
            new_root.left = build_left(cur_val, lo, ino_root_i - 1)
            new_root.right = build_right(cur_val, lo, ino_root_i - 1)
            return new_root

        def build_right(root_val, lo, hi):
            pre_root_i = pre[root_val]
            ino_root_i = ino[root_val]

            if ino_root_i == hi:
                return None
            left_size = ino_root_i - lo
            cur_val = preorder[pre_root_i + 1 + left_size]
            new_root = TreeNode(cur_val)
            new_root.left = build_left(cur_val, ino_root_i + 1, hi)
            new_root.right = build_right(cur_val, ino_root_i + 1, hi)
            return new_root
        
        n = len(inorder)
        root.left = build_left(root.val, 0, n - 1)
        root.right = build_right(root.val, 0, n - 1)

        return root