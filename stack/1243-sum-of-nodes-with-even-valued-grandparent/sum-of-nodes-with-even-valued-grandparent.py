# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def sumEvenGrandparent(self, root: TreeNode | None) -> int:
        p=deque([(root,None,None)])
        ans=0
        while p:
            node,parent,gp=p.popleft()
            if gp and gp.val%2==0:
                ans+=node.val
            if node.left:
                p.append((node.left,node,parent))
            if node.right:
                p.append((node.right,node,parent))
        return ans