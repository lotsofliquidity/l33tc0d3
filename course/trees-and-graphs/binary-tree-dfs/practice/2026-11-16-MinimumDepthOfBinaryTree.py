from __future__ import annotations

from typing import NoDefault, Optional


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def minDepth(self, root: Optional[TreeNode]) -> int:
        def dfs(node, curr):
            if not node:
                return 0

            ans = 0
            if node.left == None and node.right == None:
                # we have reached the leaf node. Capture the length.
                return max(ans, curr) + 1

            dfs(root.left)
            dfs(root.right)

            return ans
        
        return dfs(root, 0)




if __name__ == "__main__":
    # Example 1: [3,9,20,null,null,15,7] → 2
    #   3
    #  / \
    # 9  20
    #   /  \
    #  15   7
    root = TreeNode(3, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7)))
    print(Solution().minDepth(root))
    # expected: 2

    # Example 2: [2,null,3,null,4,null,5,null,6] → 5
    # 2
    #  \
    #   3
    #    \
    #     4
    #      \
    #       5
    #        \
    #         6
    root2 = TreeNode(2, None, TreeNode(3, None, TreeNode(4, None, TreeNode(5, None, TreeNode(6)))))
    print(Solution().minDepth(root2))
    # expected: 5
