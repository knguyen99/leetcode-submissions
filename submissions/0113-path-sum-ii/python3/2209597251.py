# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def pathSum(self, root: TreeNode | None, targetSum: int) -> list[list[int]]:
        ans = []
        def helper(node, curr, path):
            if not node:
                return False
            elif not node.left and not node.right and curr + node.val == targetSum:
                ans.append(path + [node.val])
            else:
                helper(node.left, curr+node.val, path + [node.val])
                helper(node.right, curr + node.val, path + [node.val])
            
        helper(root, 0, [])
        return ans
