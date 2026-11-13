from __future__ import annotations


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        pass


if __name__ == "__main__":
    #       3
    #      / \
    #     1   4
    #    /   / \
    #   3   1   5
    root = TreeNode(3, TreeNode(1, TreeNode(3)), TreeNode(4, TreeNode(1), TreeNode(5)))
    print(Solution().goodNodes(root))
    # expected: 4
