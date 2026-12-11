# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        if not root:
            return ''
        output = []
        def preorder(node):
            if not node:
                output.append(None)
                return
                
            output.append(node.val)
            preorder(node.left)
            preorder(node.right)

        preorder(root)
        output = ",".join(map(lambda i: str(i) if i else '', output))
        return output

        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        if not data:
            return None
        
        preorder = [int(i) if i else None for i in data.split(',')]



        i = 0
        def reconstruct():
            nonlocal i
            if not preorder[i]:
                i += 1
                return None
            node = TreeNode(preorder[i])
            i += 1
            node.left = reconstruct()
            node.right = reconstruct()
            return node 
            
        root = reconstruct()
        return root





