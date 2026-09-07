# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p , q) -> bool:
        if p is None and q is None:
            print(f"return True: p is None and q is None")
            return True
        if p is None and q is not None:
            print(f"return False: p is None and q is not None")
            return False
        if p is not None and q is None:
            print(f"return False: p is not None and q is None")
            return False
        if p.val != q.val:
            print(f"return False: p.val != q.val")
            return False
        else:
            print(f"[{p.val}, {q.val}]")
            left = self.isSameTree(p.left, q.left)
            right = self.isSameTree(p.right, q.right)
            if left == False or right == False:
                return False
            
        return True
        