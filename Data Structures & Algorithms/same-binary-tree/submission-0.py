# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        qpreorder = []
        ppreorder = []

        def preorder(node, lst):
            if not node:
                lst.append(0)
                return

            lst.append(node.val)
            preorder(node.left, lst)
            preorder(node.right, lst)

        preorder(q, qpreorder)
        preorder(p, ppreorder)

        print(qpreorder, ppreorder)
        return qpreorder == ppreorder
        
            