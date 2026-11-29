# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        if not root:
            return True
        
        def dfs(root: Optional[TreeNode]) -> tuple[bool, int]:
            if not root:
                return [True, 0]
            left = dfs(root.left)
            right = dfs(root.right)

            balanced = abs(left[1] - right[1]) <= 1 
            height = 1 + (left[1] if left[1] > right[1] else right[1])

            return (balanced and left[0] and right[0], height)

        return dfs(root)[0]
