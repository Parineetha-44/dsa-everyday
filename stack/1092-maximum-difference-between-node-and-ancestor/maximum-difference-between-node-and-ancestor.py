# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxAncestorDiff(self, root: TreeNode | None) -> int:
        p=[(root,root.val,root.val)]
        ans=0
        while p:
            node,mini,maxi=p.pop()
            ans = max(ans, abs(node.val - mini), abs(node.val - maxi))
            mini = min(mini, node.val)
            maxi = max(maxi, node.val)
            if node.left:
                p.append((node.left, mini, maxi))
            if node.right:
                p.append((node.right, mini, maxi))
        return ans