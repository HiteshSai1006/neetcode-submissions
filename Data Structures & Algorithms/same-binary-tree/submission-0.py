# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        self.same= True 
        def traverse(p,q):
            if p is None and q is None:
                return 
            if p is None or q is None:
                self.same = False
                return
            if p.val != q.val:
                self.same = False
                return 
            traverse(p.left,q.left)
            traverse(p.right,q.right)
        traverse(p,q)
        return self.same
            
        
        