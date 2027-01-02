# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def findSecondMinimumValue(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: int
        """
        
        min_val = root.val
        
        def find_node(node):
            if not node:
                return float('inf')
            
            if node.val > min_val:
                return node.val
            
            left_ans = find_node(node.left)
            right_ans = find_node(node.right)
            return min(left_ans, right_ans)
            
        ans = find_node(root)
        
        return ans if ans != float('inf') else -1