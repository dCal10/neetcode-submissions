# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        ans = 0
        count = 0
        def inorder(root: Optional[TreeNode]) -> None:
            nonlocal count
            nonlocal ans
            if not root:
                return
            inorder(root.left)
            count += 1
            print(count)
            if count == k:
                ans = root.val
            inorder(root.right)
        inorder(root)
        return ans
            