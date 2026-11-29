# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []

        res = [[root.val]]
        q = deque()
        q.append(root)

        while len(q) > 0:
            levelRes = []
            for _ in range(len(q)):
                node = q.popleft()
                if node.left:
                    q.append(node.left)
                    levelRes.append(node.left.val)
                if node.right:
                    q.append(node.right)
                    levelRes.append(node.right.val)
            if len(levelRes) > 0:
                res.append(levelRes)

        return res
