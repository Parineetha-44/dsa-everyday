# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def binaryTreePaths(self, root: TreeNode | None) -> list[str]:
        p=[(root,str(root.val))]
        ans=[]
        while p:
            node,path=p.pop()
            if node.left is None and node.right is None:
                ans.append(path)
            if node.left:
                p.append((node.left,path + "->"+ str(node.left.val)))
            if node.right:
                p.append((node.right,path + "->" + str(node.right.val)))
        return ans
        