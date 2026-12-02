'''
Definition for Node
class Node:
    def __init__(self, val):
        self.data = val
        self.left = None
        self.right = None
'''

class Solution:
    def kthSmallest(self, root, k): 
        p=[root]
        a=[]
        while p:
            node=p.pop()
            a.append(node.data)
            if node.left:
                p.append(node.left)
            if node.right:
                p.append(node.right)
        a.sort()
        if k>len(a) or k<=0:
            return -1
        else:
            return a[k-1]
            