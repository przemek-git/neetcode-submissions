# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def hasPathSum(self, root: Optional[TreeNode], targetSum: int) -> bool:
        def dfs(root, remainingSum):
            if not root:
                return False

            remainingSum -= root.val

            if remainingSum == 0 and not root.left and not root.right:
                return True

            leftSum = dfs(root.left, remainingSum)        
            rightSum = dfs(root.right, remainingSum)

            return leftSum or rightSum 

        return dfs(root, targetSum)