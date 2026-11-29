class TreeMap:
    
    class Node:
        def __init__(self, key, val, left = None, right = None):
            self.key = key
            self.val = val
            self.left = left
            self.right = right

    def __init__(self):
        self.root = None

    def insert(self, key: int, val: int) -> None:
        parent = None
        cur = self.root
        right = False

        while cur:
            if key == cur.key:
                cur.val = val
                return
            elif key > cur.key:
                parent = cur
                cur = cur.right
                right = True
            else:
                parent = cur
                cur = cur.left
                right = False

        node = self.Node(key, val)
        if parent:
            if right:
                parent.right = node
            else:
                parent.left = node
        else:
            self.root = node
            
    def get(self, key: int) -> int:
        cur = self.root
        
        while cur and cur.key != key:
            if key > cur.key:
                cur = cur.right
            else:
                cur = cur.left

        if cur:
            return cur.val
        return -1


    def getMin(self) -> int:
        cur = self.root
    
        while cur and cur.left:
            cur = cur.left
        
        return -1 if not cur else cur.val


    def getMax(self) -> int:
        cur = self.root

        while cur and cur.right:
            cur = cur.right
        
        return -1 if not cur else cur.val

    def remove(self, key: int) -> None:
        parent = None
        cur = self.root
        
        while cur and cur.key != key:
            if key > cur.key:
                parent = cur
                cur = cur.right
            else:
                parent = cur
                cur = cur.left
        if not cur:
            return

        if cur.left and cur.right:
            maxParent = cur
            maxLeft = cur.left
            while maxLeft.right:
                maxParent = maxLeft
                maxLeft = maxLeft.right

            cur.key = maxLeft.key
            cur.val = maxLeft.val
            parent = maxParent
            cur = maxLeft

        child = cur.left if cur.left else cur.right
        if not parent:
            self.root = child
        elif parent.left == cur:
            parent.left = child
        else:
            parent.right = child


    def getInorderKeys(self) -> List[int]:
        res = []
        def dfs(root):
            if not root:
                return
            dfs(root.left)
            res.append(root.key)
            dfs(root.right)
        dfs(self.root)
        return res
