# Binary tree DFS

## In one sentence
DFS walks a binary tree by going deep along one branch before the other — usually via recursion on `left`/`right`, or the same idea with an explicit stack.

## When to use it
- Answer depends on a root→node path (sum, max-so-far, “is this a leaf?”)
- Answer at a node is “combine left answer + right answer” (depth, same-tree, LCA)
- You need to visit every node once and the order of going deep first is fine

## Core idea / invariant
**Base case first, then recurse.** Empty node (`None`) returns a neutral answer. For a real node, recurse on both children and combine. Preorder / inorder / postorder only change *when* you use `node.val` relative to the two recursive calls. Iterative DFS is the same walk with a stack of `(node, state)` instead of the call stack.

## Pattern / template
```python
# visit order (print = “use the node”)
# preorder:  node → left → right
# inorder:   left → node → right
# postorder: left → right → node

def dfs(node):
    if not node:
        return BASE  # 0, False, None, …
    left = dfs(node.left)
    right = dfs(node.right)
    return combine(node, left, right)

# iterative: push (node, extra_state) — depth, path sum, max_so_far, …
stack = [(root, initial_state)]
while stack:
    node, state = stack.pop()
    # handle node / update ans
    if node.left:
        stack.append((node.left, next_state))
    if node.right:
        stack.append((node.right, next_state))
```

## Complexity
- Time: O(n) — each node once
- Space: O(h) recursion or stack (worst O(n) if skewed)

## Pitfalls
- Forgetting `if not node: return …` before touching `.val` / `.left` / `.right`
- Checking “leaf” wrong — need **both** children `None`, not just one
- Mutating a shared path sum / max when you should pass a *new* value into each child
- LCA: returning a node from one side means “found in this subtree,” not “this side is the answer” unless the other side is empty
- Iterative: forgetting to push both children, or pushing without the updated state

## Tiny example
Max depth on a 3-node tree: root → left leaf, right leaf.

- `maxDepth(leaf)` → `max(0, 0) + 1 = 1`
- `maxDepth(root)` → `max(1, 1) + 1 = 2`

Path sum with target 5 on `1 → 2`, `1 → 3`: only at leaves compare `curr + node.val` to target.

## Related
- Parent: [binary-trees](../binary-trees/notes.md) — what a tree/subtree is
- Next up usually: binary tree **BFS** (level order / queue)
- Prefer recursive first in interviews; know iterative exists for stack-overflow / “no recursion” constraints
