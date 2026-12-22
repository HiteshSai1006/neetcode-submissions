# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        def TraverseCheck(p,q):
            if (p is None) != (q is None):
                return False
            elif p is None and q is None :
                return True

            if p.val != q.val:
                return False
            return TraverseCheck(p.left, q.left) and TraverseCheck(p.right, q.right)
        
        def FindRoot(root,subRoot):
            if root is None:
                return False
            if root.val == subRoot.val and TraverseCheck(root,subRoot):
                return True
            else:
                return FindRoot(root.left,subRoot) or FindRoot(root.right,subRoot)

        return FindRoot(root,subRoot)
     

        

                
        