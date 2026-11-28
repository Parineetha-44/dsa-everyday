# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rangeSumBST(self, root: TreeNode | None, low: int, high: int) -> int:
        p=[root]
        ans=0
        while p:
            node=p.pop()
            if node.val>=low and node.val<=high:
                ans+=node.val
            if node.left:
                p.append(node.left)
            if node.right:
                p.append(node.right)
        return ans