# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def findTarget(self, root: Optional[TreeNode], k: int) -> bool:
        ans=0
        def other(x,curr):
            p=[(root)]
            while p:
                node=p.pop()
                if node!=curr and node.val==k-x:
                   return True
                if node.left:
                    p.append(node.left)
                if node.right:
                    p.append(node.right)
            return False
        p=[(root)]
        while p:
            node=p.pop()
            x=node.val
            if other(x,node):
                return True
            if node.left:
                p.append(node.left)
            if node.right:
                p.append(node.right)
        return False
           