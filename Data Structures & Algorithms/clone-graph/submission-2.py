"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        oldNewMap = {}

        def dfs(node):
            if node in oldNewMap:
                return oldNewMap[node]
            
            new = Node(node.val)
            oldNewMap[node] = new

            for n in node.neighbors:
                new.neighbors.append(dfs(n))

            return new

        return dfs(node) if node else None