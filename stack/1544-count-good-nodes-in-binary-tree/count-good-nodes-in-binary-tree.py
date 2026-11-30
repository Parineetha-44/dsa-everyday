# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        p=[(root,root.val)]
        ans=0
        while p:
            node,maxi=p.pop()
            if node.val>=maxi:
                ans+=1
            maxi=max(maxi,node.val)
            if node.left:
                p.append((node.left,maxi))
            if node.right:
                p.append((node.right,maxi))
        return ans
