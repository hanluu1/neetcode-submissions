"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        oldToNew = {}

        if not node:
            return None

        def clone(node):
            if node in oldToNew:
                return oldToNew[node]
            #copy the node
            copy = Node(node.val)
            oldToNew[node] = copy
            for nb in node.neighbors:
                copy.neighbors.append(clone(nb))
            return copy
        return clone(node)
