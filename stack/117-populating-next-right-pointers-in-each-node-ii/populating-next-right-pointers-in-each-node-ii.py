"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, left: 'Node' = None, right: 'Node' = None, next: 'Node' = None):
        self.val = val
        self.left = left
        self.right = right
        self.next = next
"""
from collections import deque
class Solution:
    def connect(self, root: 'Node') -> 'Node':
        if not root:
            return root
        p=deque([root])
        while p:
            size=len(p)
            prev=None
            for i in range(size):
                node=p.popleft()
                if prev:
                    prev.next=node
                prev=node
                if node.left:
                    p.append(node.left)
                if node.right:
                    p.append(node.right)
            
        return root
        