# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def leafSimilar(self, root1: TreeNode | None, root2: TreeNode | None) -> bool:
        p=[root1]
        a=[root2]
        x=[]
        y=[]
        while p:
            node1=p.pop()
            if node1.left is None and node1.right is None:
                x.append(node1.val)
            if node1.right:
                p.append(node1.right)
            if node1.left:
                p.append(node1.left)
        while a:
            node2=a.pop()
            if node2.left is None and node2.right is None:
                y.append(node2.val)
            if node2.right:
                a.append(node2.right)
            if node2.left:
                a.append(node2.left)
        return x==y