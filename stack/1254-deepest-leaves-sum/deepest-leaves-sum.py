# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def deepestLeavesSum(self, root: TreeNode | None) -> int:
        p=deque([root])
        while p:
            size=len(p)
            sum=0
            for i in range(size):
                node=p.popleft()
                sum+=node.val
                if node.left:
                    p.append(node.left)
                if node.right:
                    p.append(node.right)
        return sum
            
        