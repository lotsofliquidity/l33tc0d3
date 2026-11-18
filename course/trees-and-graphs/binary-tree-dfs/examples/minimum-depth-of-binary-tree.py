"""
Problem: Minimum Depth of Binary Tree (LeetCode 111)
Chapter: trees-and-graphs / binary-tree-dfs
Source: session solution (exercise — not in the course article copies)

Unlike maxDepth, a missing child is not depth 0 toward a leaf — you only
follow sides that exist. A one-child node must go down that child.
"""

from __future__ import annotations

from typing import Optional


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def minDepth(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0

        # leaf: both children missing
        if not root.left and not root.right:
            return 1

        # only one child — must go that way (empty side is not a leaf path)
        if not root.left:
            return self.minDepth(root.right) + 1
        if not root.right:
            return self.minDepth(root.left) + 1

        return min(self.minDepth(root.left), self.minDepth(root.right)) + 1


if __name__ == "__main__":
    root = TreeNode(3, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7)))
    print(Solution().minDepth(root))
    # expected: 2

    root2 = TreeNode(2, None, TreeNode(3, None, TreeNode(4, None, TreeNode(5, None, TreeNode(6)))))
    print(Solution().minDepth(root2))
    # expected: 5
