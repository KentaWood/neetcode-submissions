# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

    def __repr__(self):
        return str(self.val)
        
class Solution:
    def inorderTraversal(self, root: Optional[TreeNode]) -> List[int]:

        ans = []

        def inorder(node: Optional[Treenode]) -> None:
            
            if not node:
                return None


            inorder(node.left)
            ans.append(node.val)
            inorder(node.right)
            
            return None
        inorder(root)
        return ans