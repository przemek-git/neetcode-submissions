# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        indexes = {val: idx for idx, val in enumerate(inorder)}
        
        current = 0
        def dfs(l, r):
            if l > r:
                return None
        
            nonlocal current
            root = TreeNode(preorder[current])
            mid = indexes[preorder[current]]
            current += 1
            root.left = dfs(l, mid - 1)
            root.right = dfs(mid + 1, r)
            return root 
        
        return dfs(0, len(inorder) - 1)
