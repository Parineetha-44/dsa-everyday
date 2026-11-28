# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def reverseOddLevels(self, root: TreeNode | None) -> TreeNode | None:
        p=deque([root])
        c=0
        level=[]
        while p:
            size=len(p)
            ans=[]
            nodes=[]
            for i in range(size):
                node=p.popleft()
                ans.append(node.val)
                nodes.append(node)
                if node.left:
                    p.append(node.left)
                if node.right:
                    p.append(node.right)
            if c%2==0:
                level.extend(ans)
            else:
                level.extend(ans[::-1])
                for i in range(size):
                    nodes[i].val = ans[::-1][i]
            c+=1

               
        return root
        