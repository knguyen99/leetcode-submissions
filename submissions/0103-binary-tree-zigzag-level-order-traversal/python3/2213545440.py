# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def zigzagLevelOrder(self, root: TreeNode | None) -> list[list[int]]:
        if not root:
            return []

        ret = []

        search = deque()
        search.append(root)
        forward = True
        
        while search:
            levellen = len(search)
            curr = [0] * levellen

            for i in range(levellen):
                curr_node = search.popleft()
                if forward:
                    curr[i] = curr_node.val
                else:
                    curr[levellen - i - 1] = curr_node.val
            
                if curr_node.left:
                    search.append(curr_node.left)
                if curr_node.right:
                    search.append(curr_node.right)
            ret.append(curr)
            forward = not forward
        return ret