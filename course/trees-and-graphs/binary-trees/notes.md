# Binary trees

## In one sentence
A binary tree is a connected graph of nodes where every node has at most two children (`left` / `right`) and exactly one parent — except the root, which has none.

## When to use it
- Input is a `TreeNode` root (or “binary tree” is named in the problem)
- Hierarchy with a single parent per node: file systems, org charts, comment threads
- You can restate the ask as “answer at this node + answers from left/right subtrees”

## Core idea / invariant
**A subtree is itself a tree.** Any node plus all its descendants is a valid binary tree rooted at that node. That is why tree problems are recursive: solve for `node.left` and `node.right`, then combine with `node`. Trees are a special case of graphs (nodes = vertices, pointers = edges), but interview “tree” problems assume no cycles and one parent per node.

## Pattern / template
```python
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

# recursive skeleton (DFS-style)
def dfs(node):
    if node is None:
        return  # base: empty tree / missing child
    # use node.val
    dfs(node.left)
    dfs(node.right)
```

Access: `root.left` / `root.right` are subtrees (or `None`). A **leaf** has both children `None`.

## Complexity
- Time: usually O(n) if you visit each node once
- Space: O(h) call-stack / recursion depth (h = height; worst O(n) if skewed)

## Pitfalls
- Treating left vs right as “different kinds” of children — convention only; both are just children
- Forgetting the empty-tree base case (`node is None`) before reading `.val` / `.left` / `.right`
- Assuming every node has two children — missing sides are `None`, not always present
- Confusing **depth** (distance from root; root = 0) with height of the whole tree
- Thinking a node can have two parents — that breaks the tree definition

## Tiny example
Root `3`, left subtree rooted at `5` (with children `6`, `2`), right subtree rooted at `1`.

- Depth of `3` = 0; depth of `5` and `1` = 1; depth of `6`/`2` = 2
- Leaves: nodes with no children (e.g. `6`, `2`, …)
- Green-box idea from the article: the tree rooted at `1` is the **right subtree of `3`** — a full binary tree on its own. Recursion means: “answer for root = combine(answer for left subtree, answer for right subtree).”

## Related
- Next: [binary-tree-dfs](../binary-tree-dfs/notes.md) — pre/in/postorder and recursive DFS problems
- Graphs: same node/edge idea, but cycles and multiple parents allowed — harder, later
- Linked lists: also nodes + pointers, but each node has at most one successor instead of two children
