# The field manual

Everything from chapters 1–8 in one place: **arrays & strings** (subarrays, two
pointers, sliding window, prefix sum), **hashing** (+ counting), **linked lists**,
**stacks**, **queues**, **monotonic**, **binary trees & DFS**.

The chapter `notes.md` files are the long form. This file is the copy you re-read
before a session: one page per pattern, every claim compressed to the sentence that
carries the reasoning.

| Time you have | Read |
|---|---|
| 3 min, before you open a problem | Part 0 only |
| 20 min refresh | Part 0 + the one pattern you're about to use (its **Your bites** note) |
| 90 min, weekend | Part 0 → one pattern → cover its template → rewrite it from memory → run its trace |

## Coming back after a break

1. **Today (45 min).** Read Part 0. Then re-solve three *closed* easy problems as a
   warm-up — [Squares of a Sorted Array](arrays-and-strings/two-pointers/squares-of-a-sorted-array.py),
   [Missing Number](hashing/examples/missing-number.py),
   [Simplify Path](stacks/string-problems/examples/simplify-path.py). These are warm-ups,
   not cold checks: no Cold run log line unless one goes wrong.
2. **This week.** Clear the overdue revisits in [`MISTAKES.md`](../MISTAKES.md) — 15 rows
   as of 2026-11-25, oldest 2026-10-22. Do them cold (20-min cap), or take the *soon*
   move if one fails twice.
3. **Then.** Part 0 + the pattern you're weakest on, and start the ladder in Part 4.

---

# Part 0 · The one-page card

## Pick the pattern from the prompt

| The prompt says | Reach for | Page |
|---|---|---|
| subarray / substring, "longest / shortest / at most / at least", metric gets worse as the window grows | sliding window | §2 |
| subarray sum, "sum between i and j", many range queries, split points, **negatives present** | prefix sum | §3 |
| "exactly k" subarrays, equal 0s and 1s, count of subarrays with a metric | prefix sum + hash map | §5 |
| sorted array, pair with a target, palindrome, in-place, merge two sequences | two pointers | §1 |
| "seen before", duplicates, frequency, group, anagram, membership instead of a scan | hash map / set | §4 |
| next / previous greater or smaller, max or min of every window | monotonic stack / deque | §10 |
| matching, nesting, "most recent", undo, deletions that cascade | stack | §8 |
| oldest first, expiring window, process in arrival order, level order | queue / deque | §9 |
| reverse / splice / merge / cycle / middle / kth from end, on nodes | linked-list pointers | §6, §7 |
| root-to-leaf, "answer at this node = combine children", subtree | tree DFS | §11 |

Two traps this table exists to prevent:

- **Contiguous or not?** *Subarray / substring* → contiguous. *Subsequence* → order
  kept, gaps allowed (two pointers, or DP later). *Subset* → order irrelevant.
  A window or a prefix sum only ever answers contiguous questions.
- **"Exactly k" is not "at most k".** At-most is monotone → window. Exactly is not
  → prefix counts. `[1,2,1,2,1]` with `k = 3` breaks every plain-window attempt.

## The seven questions before you type

1. **Invariant.** One sentence, about the *data*: "after each step, X holds Y."
   If you can't say it, you don't have the algorithm yet — you have a shape.
2. **Roles.** Say out loud what each pointer/variable *is for*: "`prev` is the front
   of the list I'm building; `curr` is the front of the list I'm consuming."
   Positional names (`prev`/`curr`) stop working at three live pointers.
3. **Guard.** Which loop condition, and does it visit the middle (`<=`) or skip it (`<`)?
4. **Seed.** What must be true before index 0 works? (table below)
5. **Return.** What exactly is `ans` / the return value at the end — and is it the
   original head or the new one?
6. **Edges.** Empty, one element, all equal, all negative, duplicates, target at
   position 0.
7. **Cost.** What am I charging per step, and what is amortized? (Every nested
   `while` in this manual is O(n) total, not O(n²) — but you must be able to say why.)

## Seeds and sentinels

These exist for exactly one reason: to make *index 0*, *the empty prefix*, or *the
first window* work. The signature failure is **right on the examples, wrong when the
answer starts at the beginning or every value is negative.**

| Pattern | Seed | Without it |
|---|---|---|
| Prefix, `n+1` convention | `prefix[0] = 0` | `prefix[b+1] - prefix[a]` is off by one for `a = 0` |
| Exact subarray count | `counts[0] = 1` | subarrays starting at index 0 are never counted |
| Longest balanced (0 → −1) | `first[0] = -1` | a balanced prefix from the start loses 1 from its length |
| Fixed-window best | `best = sum(a[:k])` | all-negative input returns 0 |
| Window shrink | `left = 0` | `right - left + 1` counts one element too many |
| Reverse a list | `prev = None` | no terminal `None`; and `curr` is `None` at the end, so you must return `prev` |
| Delete / swap at the head | `dummy = ListNode(0, head)` | the node you must return is no longer the original head |
| Merge two sorted arrays | `out = [0] * (n + m)` + write index | `append` puts values in discovery order, not answer order |

## Cost card

| Pattern | Time | Extra space | The thing you are charging |
|---|---|---|---|
| Two pointers | O(n) / O(n+m) | O(1) | one pointer move per step |
| Sliding window | O(n) | O(1), or O(k) with a map | right moves n times, left ≤ n times |
| Prefix sum | O(n) build, O(1) per query | O(n), or O(1) with a running prefix | one add per element |
| Hash map / set | O(1) average per op | O(n) | one hash per op; a string key of length m costs O(m) |
| Linked list walk | O(n) | O(1) | one node per step |
| Stack | O(n) | O(n) worst | each item pushed once, popped once |
| Deque (queue) | O(1) per end op | O(window) | no shifting |
| Monotonic | O(n) amortized | O(n) stack, O(k) window deque | each index pushed once, popped once |
| Tree DFS | O(n) | O(h) recursion, O(n) worst | one visit per node |

## Ten-second submit check

- [ ] Does the answer start at index 0 in my head? (seed table)
- [ ] Did I run the empty / one-element / all-negative case?
- [ ] `right - left + 1`, not `right - left`.
- [ ] Every variable I advance is advanced on **every** path (including after a `continue`).
- [ ] `len(x)` vs `len(x) - 1` — am I naming a count or a position?
- [ ] Popping / indexing only behind an emptiness guard.
- [ ] Return value: the new head, not the old one; `ans`, not a local.
- [ ] Can I say the invariant in one sentence? If not, it's not done.

---

# Part 1 · The patterns

## §1 · Two pointers — converge and lockstep

**Signal.** Sorted input and a pair; palindrome; in-place reversal; merging two sorted
sequences; "consume both inputs" subsequence checks.

**Invariant (converge).** Everything outside `[l, r]` is already decided. For a sorted
pair-sum, `a[l]` is the smallest usable value and `a[r]` the largest — so a sum that is
too big can only be fixed by moving `r`, and a sum that is too small only by moving `l`.
That one sentence is the whole correctness argument.

```python
l, r = 0, len(a) - 1
while l < r:
    s = a[l] + a[r]
    if s == target:
        return True
    if s < target:
        l += 1
    else:
        r -= 1
```

**Invariant (lockstep).** Everything before `i` in `s` is matched, in order, inside
everything before `j` in `t` — and only `i` advances on a match.

```python
i = j = 0
while i < len(s) and j < len(t):
    if s[i] == t[j]:
        i += 1
    j += 1
return i == len(s)
```

**Building an output array.** Pre-size `out = [0] * n` and keep a write index. Point it
the way the answer runs: forward for a merge (small → large), backward for sorted squares
(you discover large → small, the answer wants small → large). "Match write direction to
discovery order" is the whole rule.

**Your bites.** `i == len(s)` inside `range(len(s))` never fires (length is a count; the
last index is `len(s) - 1`). Reversing a word built as a `right - left` slice using
positions from the original string → `IndexError`. The final segment after the loop
placed inside the loop → it runs per character. `<` where `<=` is needed (sorted squares
leaves a hole that looks fine on lucky cases).

**Trace.** `[1,2,4,6,8,9,14,15]`, target 13: `1+15=16`→r; `1+14=15`→r; `1+9=10`→l;
`2+9=11`→l; `4+9=13` ✓. Each step moved exactly one pointer, so the loop is linear.

## §2 · Sliding window

**Signal.** Contiguous slice, a validity rule, and a *best* (longest / shortest / max) or
a *count*. The rule must get monotonically worse as the window grows: sums of positives,
products of positives, count of zeros/odds, distinct count. **Negatives break it** —
removing an element can raise the sum, so the dead-left argument fails.

**Invariant.** After each `right` step and its shrinks, `[left, right]` is valid. `left`
only ever moves forward, because once a window is invalid every window that still
contains that `left` is also invalid — that start is dead for the rest of the scan.

```python
left = 0
ans = 0
curr = 0                      # the constraint metric
for right, x in enumerate(a):
    curr += x                 # 1. add
    while curr > limit:       # 2. shrink until valid
        curr -= a[left]
        left += 1
    ans = max(ans, right - left + 1)   # 3. use the window
```

- **Count** of valid subarrays: `ans += right - left + 1` — every start in
  `[left, right]` gives one. Not `max`.
- **Fixed size k**: adjacent windows differ by two elements, so `curr += a[i] - a[i-k]`.
  Build the first window once; seed `best` from it (all-negative input).
- **Max average, fixed k**: same `k` every time, so max sum ⇔ max average. Divide once
  at the end.

**Why it's linear.** `right` advances n times; `left` advances at most n times *in
total*, so the inner `while` is amortized O(1) per outer step.

**Your bites.** Re-summing the window each step (O(n·k)). Forgetting the removal in the
fixed-size version. `nums[i] == '0'` on `[1,0,1]` — compare to the type you actually
have. Count problems updating `max(length)` instead of accumulating. `k <= 1` with a
product constraint (no valid window of positives exists).

**Trace.** `[3,2,1,3,1,1]`, sum ≤ 5: `[3]`→`[3,2]`(5)→`[3,2,1]`(6) shrink→`[2,1]`→…
The leading `3` never comes back, because any extension of it only grows the sum.

## §3 · Prefix sums

**Signal.** Many range sums, "sum of a slice", a split point, or negatives that rule out
a window. One build, then O(1) per range.

**Invariant.** `prefix[j] - prefix[i-1]` removes everything before `i`, leaving exactly
`i..j`. Two conventions — pick one and stay in it:

| Convention | Shape | Sum of `a[i..j]` |
|---|---|---|
| **Through `i`** | `prefix[i] = sum(a[0..i])`, length `n` | `prefix[j] - prefix[i-1]`, special-case `i == 0` |
| **Before `i`** (bookmarks) | `prefix[i] = sum(a[0..i-1])`, length `n+1` | `prefix[j+1] - prefix[i]`, no special case |

```python
# bookmarks: prefix[x] sits just before element x
prefix = [0] * (n + 1)
for i, x in enumerate(a):
    prefix[i + 1] = prefix[i] + x
# k-radius centre i covers i-k .. i+k  → 2k+1 elements
if i - k >= 0 and i + k < n:
    total = prefix[i + k + 1] - prefix[i - k]
    ans.append(total // (2 * k + 1))
else:
    ans.append(-1)
```

**Space trick.** If you only ever need prefixes left-to-right, keep `left = 0`, add as
you go, and precompute `total = sum(a)`; the right part is `total - left`. O(1) extra.

**Your bites.** `2k` instead of `2k+1` (the window includes the centre). Appending into
an already `[-1] * n` list. Dividing each element instead of the window sum. A
`k < n`-style guard that crashes. Building the prefix and then re-summing the range
anyway — the classic "did the work, didn't use it".

**Trace.** `[5,2,1,6,3,8]` → `prefix = [0,5,7,8,14,17,25]`. `a[2..4] = 1+6+3 = 10`
= `prefix[5] - prefix[2] = 17 - 7`. The `+1` is "count `j` in too", nothing else.

## §4 · Hashing

**Signal.** "Have I seen this?", frequency, grouping by a property, or an inner
`x in list` that would make the loop quadratic.

**Invariant.** A map answers exactly **one** question. Write that question down before
coding — "losses per player", "first index of this balance", "max value for this digit
sum". Every bug in this chapter came from the map answering a *different* question than
the one being asked.

```python
from collections import defaultdict

seen = set()                # existence only — the cheap fit
counts = defaultdict(int)   # missing key starts at 0
counts[x] += 1              # frequency
x in counts                 # membership
```

Never start from a bare `{}`: `d[k] += 1` raises `KeyError`, and a `defaultdict(int)`
lookup *writes* the key.

**Group-identifier patterns.**

| Idea | Key | Value (keep it minimal) |
|---|---|---|
| Group anagrams | `"".join(sorted(s))` | list of originals |
| Shortest repeat distance | the value | **last index seen** |
| Max pair with equal digit sum | digit sum | **largest number seen** |
| Equal row/column pairs | `tuple(row)` | count of occurrences |

**Bites to avoid.** `set` when you need counts (duplicates vanish); `dict` when you only
need existence (dead weight); indexing a set by position (`seen[i]` → `TypeError`);
storing the thing you *searched for* instead of the thing you *found*; a variable that
shadows the container name (`for count in …` over `count`); a list used as a key
(`tuple` it).

## §5 · Counting: frequencies, exact subarrays, balanced windows

**Signal.** "Exactly k" subarrays, equal numbers of two things, at most k distinct, or
"appears in every list".

**Invariant (exact).** A subarray sum is the difference of two prefixes. With the right
end fixed at `curr`, each earlier prefix equal to `curr - k` is one valid left end. So
the map stores **prefix values → how many times they occurred**, and the answer is
`counts[curr - k]`.

```python
counts = defaultdict(int)
counts[0] = 1                  # the empty prefix: makes index-0 subarrays count
curr = ans = 0
for x in nums:
    curr += x                  # or += x % 2 for "exactly k odds"
    ans += counts[curr - k]
    counts[curr] += 1
```

**Invariant (longest, equal 0s and 1s).** Map 0 → −1 and 1 → +1. Equal counts means the
running balance repeats, so the same balance twice bounds a zero-sum stretch. It is a
*length*, so store the **earliest** index and never overwrite it.

```python
first = defaultdict(int)
first[0] = -1                  # empty prefix sits before index 0
balance = ans = 0
for i, x in enumerate(nums):
    balance += 1 if x == 1 else -1
    if balance in first:
        ans = max(ans, i - first[balance])
    else:
        first[balance] = i
```

**At most k distinct** — window, and delete keys at count 0, or `len(counts)` lies:

```python
counts = defaultdict(int)
left = ans = 0
for right, c in enumerate(s):
    counts[c] += 1
    while len(counts) > k:
        counts[s[left]] -= 1
        if counts[s[left]] == 0:
            del counts[s[left]]
        left += 1
    ans = max(ans, right - left + 1)
```

**Your bites.** Missing `counts[0] = 1` (index-0 subarrays vanish). Never seeding
`first[0] = -1`. Only accumulating `curr` but never looking the map up, or never
updating the map. Storing `curr - k` instead of `curr`. `first[b] is not None` on a
`defaultdict(int)` — a missing key returns and *stores* 0; use `b in first`. Overwriting
a seen balance, which shortens the answer. Counting every appearance when the map was
supposed to count only losses.

**Trace.** `[1,2,1,2,1]`, k = 3 → `curr` runs 1, 3, 4, 6, 7; `curr−k` = −2, 0, 1, 3, 4;
hits on 0, 1, 3, 4 → **4** subarrays. The first hit exists only because of the seed.

## §6 · Linked lists: reversal and local surgery

**Signal.** "Reverse", "swap in pairs", "remove", "merge", "splice". The work is
rewiring `next`, never shifting values.

**Invariant (reverse).** Think **two lanes**, not one line. `prev` is the front of the
**new** chain (already reversed); `curr` is the front of the **old** chain. Each pass
moves one node from old to new.

```python
prev, curr = None, head
while curr:
    next_node = curr.next   # 1. because line 2 destroys it
    curr.next = prev        # 2. the only line that changes the list
    prev = curr             # 3. must follow: otherwise curr.next = curr (self-loop)
    curr = next_node        # 4. must be last: only line that needs old curr
return prev                 # curr is None; prev is the whole new chain
```

The order is forced by data flow, not style. `while curr:` is the **reversal** guard — a
one-node list still qualifies.

**Invariant (pair swap, sentinel shape).** `prev` is the last node of the finished part,
`A`/`B` are the pair, `C` is the first untouched node. One shape, every iteration
identical, no first-pair special case:

```python
dummy = ListNode(0, head)
prev = dummy
while prev.next and prev.next.next:
    first, second = prev.next, prev.next.next
    first.next = second.next    # A -> C
    second.next = first         # B -> A
    prev.next = second          # finished part -> B
    prev = first                # A is now the tail of the finished part
return dummy.next
```

**Your bites.** Flipping before saving the rest (unreachable suffix). Declaring
`prev`/`curr` and leaving the body empty. Mixing `head` into the reverse body
(`next_node = head.next`), so the walker never leaves the first node. Writing the
*pair-swap* guard into a plain reversal, so the loop never runs. Leaving `A.next -> B`
alongside `B.next -> A` → two-node cycle, `C` unreachable. Advancing after a delete, so a
run of 3+ duplicates leaves one behind. Forgetting to `return`. Confusing a **saved front
reference** (`saved = head`, dedupe) with a **sentinel** (`dummy = ListNode(0, head)`,
delete-the-head cases). `left`/`right` in "reverse between positions" are **positions**,
so the walker must move on every step, including the prefix.

**Trace.** `1→2→3→4`: `1→None`; `2→1`; `3→2→1`; `4→3→2→1`, `curr` None, return `prev`.

## §7 · Fast and slow pointers

**Signal.** Unknown length + middle / cycle / kth-from-end, in O(1) space.

**Invariant.** After each step, `fast` has covered twice what `slow` has — so when
`fast` reaches the end, `slow` is at the middle; if the list loops, `fast` closes the gap
one node per step and they meet.

```python
slow = fast = head
while fast and fast.next:      # guard belongs to the two-step move
    slow = slow.next
    fast = fast.next.next
```

**Bites.** `fast.next.next` without `fast and fast.next`. Reading `slow == fast` as
"middle found" on a non-cyclic list — only a cycle produces a meeting. For kth-from-end,
give `fast` the k-node head start first, then move both together.

## §8 · Stack

**Signal.** The thing that resolves next is the thing you saw **most recently**:
nesting, matching pairs, undo/backspace, deletions that expose new neighbours.

**Invariant — always state it as a sentence about the stack.**

| Problem | The sentence |
|---|---|
| Valid Parentheses | the stack holds openers still unresolved; the top is the most recent one |
| Adjacent dupes / String Great | the stack **is** the fully reduced form of the processed prefix |
| Simplify Path | the stack is the path so far, one entry per directory |

That second sentence does two jobs at once: a new character can only pair with the
**top** (everything deeper already survived), and popping exposes a pair that was already
checked — so **one `if`, no `while`**. A `while` answers a different question ("is there
any cancelable pair anywhere?") and hides bugs.

```python
# brackets
matching = {"(": ")", "[": "]", "{": "}"}
stack = []
for c in s:
    if c in matching:
        stack.append(c)
    elif not stack or matching[stack.pop()] != c:
        return False
return not stack            # leftovers like "(){" are invalid
```

```python
# adjacent cancellation (also 1544, with a case test)
stack = []
for c in s:
    if stack and stack[-1] == c.swapcase():
        stack.pop()
    else:
        stack.append(c)
return "".join(stack)
```

**Bites.** Popping on empty (lone closer, leading `#`, more `#` than letters). Forgetting
the final empty check. Comparing a character to a boolean. Building the cancel test from
three conditions instead of "same letter, different case". Deriving the pop condition by
running until green — that is the signal you don't have the invariant. `Simplify Path`:
splitting into tokens (`.`, `..`, `...` are whole tokens; `.` and `""` skip, `..` pops
behind an empty-stack guard, `...` is a real name). Reaching for a stack when the
**oldest** unmatched item must resolve first — that's a queue.

## §9 · Queue / deque

**Signal.** Oldest-first processing, an expiring window ("in the last 3000 ms"), or BFS.

**Invariant.** The deque holds exactly the live set, in arrival order. Items leave only
from the front, and only when they can never be needed again.

```python
from collections import deque

q = deque()
q.append(x)      # back    — enqueue
q.popleft()      # front   — dequeue, O(1)
q[0]             # peek
if q:            # emptiness guard before either end
    ...
```

```python
class RecentCounter:
    def __init__(self):
        self.q = deque()

    def ping(self, t: int) -> int:
        self.q.append(t)
        while self.q[0] < t - 3000:   # the boundary value is still inside
            self.q.popleft()
        return len(self.q)
```

**Moving average**: keep `total` and the window on `self`; append once, evict if over
size, then divide by *what is actually held* (`len(self.q)`), not by the requested size.

```python
class MovingAverage:
    def __init__(self, size: int):
        self.q = deque()
        self.size = size
        self.total = 0

    def next(self, val: int) -> float:
        self.q.append(val)
        self.total += val
        if len(self.q) > self.size:
            self.total -= self.q.popleft()
        return self.total / len(self.q)
```

**Bites.** `list.pop(0)` — correct but O(n), so the whole loop goes quadratic. Expiring
with `<=` (the boundary value belongs to the window). Local variables where the state
must live on `self` — every call restarts from 0. Letting the eviction branch own the
append, so the incoming value is enqueued only on the non-evicting path.

## §10 · Monotonic stack / deque

**Signal.** Next/previous greater or smaller; max or min of every window; "longest
subarray with max − min ≤ limit". Brute force is "scan until something better" → O(n²).

**Invariant.** The container is **always sorted** (non-increasing or non-decreasing).
Popping is safe because a newer element that is at least as good dominates the older one
forever — the older one can never be an answer again.

Say four things after each iteration: what each item represents, what order is
maintained, why only the top/front matters, and why a discarded item is truly dead.

**Direction is a decision, not a style.**

| Pop while | Kept order | Equal elements |
|---|---|---|
| `stack[-1] < num` | non-increasing | survive |
| `stack[-1] <= num` | strictly decreasing | discarded |
| `stack[-1] > num` | non-decreasing | survive |
| `stack[-1] >= num` | strictly increasing | discarded |

**Same invariant, three different jobs — the answer moves.**

```python
# next greater (Daily Temperatures): the current item ANSWERS the ones it pops
def dailyTemperatures(self, temps: list[int]) -> list[int]:
    ans = [0] * len(temps)
    stack = []                      # indices, non-increasing by temperature
    for i, t in enumerate(temps):
        while stack and temps[stack[-1]] < t:
            j = stack.pop()
            ans[j] = i - j
        stack.append(i)
    return ans
```

```python
# previous greater: pop the ones that can't answer, then READ the top
def previousGreater(nums: list[int]) -> list[int]:
    ans = [-1] * len(nums)
    stack = []
    for i, x in enumerate(nums):
        while stack and nums[stack[-1]] <= x:
            stack.pop()
        ans[i] = stack[-1] if stack else -1
        stack.append(i)
    return ans
```

```python
# sliding-window max: expire front, evict dominated back, push, read front
def maxSlidingWindow(nums: list[int], k: int) -> list[int]:
    dq, ans = deque(), []
    for i, x in enumerate(nums):
        while dq and dq[0] <= i - k:      # 1. expired
            dq.popleft()
        while dq and nums[dq[-1]] <= x:   # 2. dominated
            dq.pop()
        dq.append(i)                      # 3. push
        if i >= k - 1:
            ans.append(nums[dq[0]])       # 4. answer off the front
    return ans
```

**Why O(n).** Each index is pushed once and popped at most once. The nested `while` is
amortized, not quadratic — that is the sentence to say out loud, not "you only go through
n elements".

**Bites.** Inverting the direction (a *decreasing* stack when hunting the next *greater*
element — nothing ever pops). Reading the front before expiring (stale max). One deque
for both max and min (`|max − min| ≤ limit` needs two). A stack for a moving window —
a window loses from the left, so it needs two working ends. Storing values when the
answer is a distance (store indices). Recalling the article's lines without the invariant
means the variant that moves *where the answer comes from* won't transfer.

**Trace.** `[40,35,32,37,50]` → answers `[4,2,1,1,0]`: at 37, both 32 and 35 pop in one
step. That double resolve is exactly why it beats brute force.

## §11 · Binary tree DFS

**Signal.** A `TreeNode` root; "root to leaf"; "answer at this node = combine the
children's answers"; subtree properties.

**Invariant.** A subtree **is** a tree, so the function must be correct for a subtree —
which is why it can call itself. Base case first (`None` → neutral value), then
`combine(node, left_answer, right_answer)`.

```python
def dfs(node, state):
    if not node:
        return BASE
    left = dfs(node.left, next_state)
    right = dfs(node.right, next_state)
    return combine(node, left, right)
```

Pre/in/post order only change **when** you use `node.val` relative to the two calls.

The five shapes worth memorizing:

```python
# depth
return 0 if not root else 1 + max(self.maxDepth(root.left), self.maxDepth(root.right))

# path sum — only a LEAF completes a path
if not root: return False
if not root.left and not root.right: return root.val == target
rest = target - root.val
return self.hasPathSum(root.left, rest) or self.hasPathSum(root.right, rest)

# minimum depth — the one-child trap: a missing side is not a depth of 0
if not root: return 0
if not root.left:  return 1 + self.minDepth(root.right)
if not root.right: return 1 + self.minDepth(root.left)
return 1 + min(self.minDepth(root.left), self.minDepth(root.right))

# same tree
if not p or not q: return p is q
return p.val == q.val and self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)

# LCA — a returned node means "found in this subtree", not "this side is the answer"
if root in (None, p, q): return root
left  = self.lowestCommonAncestor(root.left, p, q)
right = self.lowestCommonAncestor(root.right, p, q)
return root if left and right else (left or right)
```

**Bites.** Reading `.val` before the `None` check. A "leaf" test that only checks one
child. Blind `min(left, right)` for minimum depth — a node with one child must follow
that child, not compare against 0. Mutating a shared path/max instead of passing a new
value down. Iterative DFS: pushing children without the updated state. Calling `dfs` with
the wrong argument (root vs node) — the crash that killed the Min Depth attempt.

---

# Part 2 · The bug taxonomy

Your 27 cold runs reduce to eight bugs. They repeat, so they're cheap to kill — but only
if you check for them *by name*.

| # | Bug | Looks like | 5-second fix |
|---|---|---|---|
| 1 | **Missing seed** | right on examples, wrong when the answer starts at index 0, or all-negative | check the seed table in Part 0 |
| 2 | **Off-by-one at a boundary** | `2k` vs `2k+1`, `right-left`, `len` vs `len-1`, `<` vs `<=` | write the last index explicitly, then the loop bound |
| 3 | **Wrong thing in the container** | storing `curr - k` instead of `curr`; counting appearances instead of losses | say the map's question in one sentence |
| 4 | **Pointer role drift** | `head` used where `curr` belongs; pair-swap guard in a reversal; loop variable shadowing the dict | say each pointer's role in words before the body |
| 5 | **Wrong container type** | `{}` where `defaultdict` is needed; set where counts are needed; list as a queue | "values or just existence?" |
| 6 | **Type mismatch** | `nums[i] == '0'` on ints; character vs boolean; `!` for `not` | print the type once |
| 7 | **Wrong index domain** | indexing a set; indexing `matches` by position; word-sized list with string positions | ask "is this a position or a value?" |
| 8 | **A path that skips the state update** | append inside `if`, walker advanced only inside a range → infinite loop | trace the branch that *doesn't* fire |

And two process bugs that outrank all eight:

- **No trace.** Every Valid Palindrome bug would have died on a two-character example.
  Freeze the code and walk one tiny input + one edge input before saying "done".
- **Invariant missing.** Passing while unable to say *why* is a No Hire signal
  (Make The String Great, Daily Temperatures). The invariant is the answer to
  "why does this work?", and it's the one thing interviewers keep probing.

---

# Part 3 · The 90-second protocol

From your own feedback file, the order that keeps you out of trouble:

1. **Restate** the ask in one sentence; name the pattern and *why* ("LIFO — the most
   recent opener must close first").
2. **Invariant**, out loud, before code: "after each step, the stack is the reduced
   prefix".
3. **Plan** the loop in three lines: add, shrink, update.
4. **Code in one pass**, hands off the keyboard while narrating; re-read each line you
   change (small edits mid-narration are where your regressions came from).
5. **Trace** one tiny input and one edge input. Say the state after each step.
6. **Cost**, then a **naming pass** (`false` not `False`; `s` vs `string`).

Two habits worth more than any extra problem: *ride out the dip* (you declared defeat on
Valid Parentheses while you were almost right), and when stuck say **what you know**
rather than "I don't know" — the reasoning is the signal being graded.

---

# Part 4 · The ladder to pro

Covered so far: arrays/strings, hashing, linked lists, stacks, queues, monotonic, tree
DFS. The patterns you're missing are also the ones that show up most in interviews, so
take them in this order — one at a time, notes → examples → practice → cold check.

| # | Topic | The signal that sends you there | Why now |
|---|---|---|---|
| 1 | **Tree BFS / level order** | "level by level", "right side view", "minimum depth" | same trees, queue instead of recursion; closes the tree chapter |
| 2 | **Graphs: DFS/BFS + adjacency** | grid, "number of islands", "connected", "shortest path in steps" | the biggest gap; grids are just trees with cycles |
| 3 | **Binary search** | sorted + "find", "minimum capacity that works", "kth smallest" | turns O(n) scans into O(log n); "search on the answer" is a top-5 interview pattern |
| 4 | **Heaps / top-k** | "k largest", "k closest", merge k lists, running median | the monotonic deque's sibling; you already know "keep only candidates" |
| 5 | **Intervals** | "merge", "overlap", "meeting rooms" | sort + one sweep; cheap to learn, high hit rate |
| 6 | **Backtracking** | "all combinations / permutations / subsets", "generate" | subsets and permutations, with pruning |
| 7 | **DP 1-D** | "number of ways", "min cost", overlapping subproblems | the hard wall — start with climbing stairs / house robber / coin change |
| 8 | **DP 2-D / grid** | two strings, edit distance, grid paths | builds directly on 1-D |
| 9 | **Tries** | "prefix", autocomplete, word search | niche but distinctive |
| 10 | **Greedy + bit tricks** | "maximum profit", xor/single-number | garnish, not a foundation |

**The standard to hit per pattern:** solve a medium cold in ≤ 20 minutes, state the
invariant in one sentence, and name the complexity without hedging. That — not problem
count — is what "pro" measures.

**Weekly shape that works with your log:** 3 new problems in the current pattern
(*notes open before the stub, shut after*) → 2 cold revisits from `MISTAKES.md` → 1
problem from an older chapter, cold. Log only what goes wrong; clean solves write
nothing.

---

# Part 5 · Drills

**A · Say the invariant (cover the right column).**

| Pattern | The sentence |
|---|---|
| Sliding window | after each step, `[left, right]` is valid; a dead left end stays dead |
| Prefix sum | `prefix[j] - prefix[i-1]` removes everything before `i` |
| Exact subarray count | each earlier prefix equal to `curr - k` is one valid left end |
| Longest balanced | equal counts → the balance repeats; keep the earliest index |
| Reverse a list | `prev` is the new chain's front, `curr` the old chain's front |
| Stack (cancel) | the stack is the fully reduced form of the prefix |
| Queue (expiring) | the deque holds exactly the live set |
| Monotonic | the container stays sorted; a dominated item is dead forever |
| Tree DFS | a subtree is a tree, so the answer combines the children's answers |

**B · Rewrite from memory, then run the trace.**

1. Reverse a linked list (four lines, in order, plus the return).
2. Swap nodes in pairs (sentinel shape).
3. Daily Temperatures (indices, non-increasing).
4. Sliding-window maximum (expire → evict → push → read).
5. Subarray Sum Equals K (seed, add, update).
6. Longest balanced binary subarray (0 → −1, seed, earliest index).
7. Minimum depth of a binary tree (the one-child trap).
8. Valid Parentheses (matching map, empty guard, final check).

**C · The 60-second pre-flight.**

> Pattern: ____. Invariant: ____. Seed: ____. Guard: ____. Return: ____.
> Edge case that would break it: ____. Time/space: ____.

If any blank is hard to fill, that's the page to re-read — not another problem.
