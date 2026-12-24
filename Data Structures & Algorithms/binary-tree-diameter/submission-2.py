# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def diameterOfBinaryTree(self, po: Optional[TreeNode]) -> int:
        self.longest = 0
        def rec(root):
            if not root:
                return 0
            else:
                left = rec(root.left)
                right  = rec(root.right)
            
                self.longest = max(self.longest, left + right)
                return 1 + max(left, right)

                # print(len1, len2)
                # return 2 #max(len1, len2) 
        rec(po)
        return self.longest