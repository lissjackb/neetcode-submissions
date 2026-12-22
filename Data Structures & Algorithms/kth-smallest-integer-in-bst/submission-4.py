# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        
        
        curr = root
        res = -1 

        while curr:
            if not curr.left:
                k -= 1
                if k == 0: 
                    res = curr.val
                curr = curr.right
            
            else:
                nxt = curr.left 
                while nxt.right and nxt.right != curr:
                    nxt = nxt.right

                if not nxt.right: 
                    nxt.right = curr
                    curr = curr.left
                else: 
                    nxt.right = None 
                    k -= 1
                    if k == 0:
                        res = curr.val 
                    curr = curr.right

        return res


                
                
            



