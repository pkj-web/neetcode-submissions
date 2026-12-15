"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        

        if not node:
            return

        oldToNew = {}

        oldToNew[node] = Node(node.val) # { 1: 1}

        q = deque([node]) # q = [ node1, ]

        while q:

            cur = q.popleft() # node 1

            for i in cur.neighbors: # i is 2
                if i not in oldToNew:

                    oldToNew[i] = Node(i.val) # { 2:2}

                    q.append(i)

                # every iteration build the cloned neighbiors 
                oldToNew[cur].neighbors.append(oldToNew[i])

        return oldToNew[node] # starting node

                