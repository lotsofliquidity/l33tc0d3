# The field manual

This manual collects the patterns from chapters 1–8: **arrays & strings** (subarrays,
two pointers, sliding window, prefix sum), **hashing** (+ counting), **linked lists**,
**stacks**, **queues**, **monotonic structures**, and **binary-tree DFS**.

The goal is not to memorize every code listing. For each pattern, learn what clues point
to it, what state the algorithm keeps, and why each update is safe. Then use the matching
course example to practise writing the code. The chapter `notes.md` files have more detail.

| Time you have | Read |
|---|---|
| 3 min, before you open a problem | Part 0 only |
| 20 min refresh | Part 0 + the one pattern you're about to use (its **Your bites** note) |
| 90 min, weekend | Part 0 → one pattern → explain its invariant → trace it → write and test the code |

# Part 0 · The one-page card

## Pick the pattern from the prompt

| The prompt says | Reach for | Page |
|---|---|---|
| contiguous subarray / substring; a window metric changes predictably when either end moves | sliding window | §2 |
| range sums or split points; especially sums with negative values | prefix sum | §3 |
| count subarrays with an exact sum or exact count of a feature (like odd numbers) | prefix sum + hash map | §5 |
| count subarrays with exactly `k` distinct values | sliding window: `at most k` minus `at most k-1` | §2 |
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
- **"Exactly k" needs the right counting method.** For an exact sum or count of a feature
  such as odd numbers, use prefix counts. For exactly `k` distinct values, count windows
  with at most `k`, then subtract the count with at most `k-1`.

## Questions to ask before coding

1. **Invariant.** One sentence, about the *data*: "after each step, X holds Y."
   If you can't say it, you don't have the algorithm yet — you have a shape.
2. **Roles.** Say out loud what each pointer/variable *is for*: in list reversal,
   `prev` is the front of the already-reversed part; `curr` is the next node from the
   original list. Names alone are not the explanation.
3. **Guard.** Which loop condition? Does it include the middle (`<=`) or stop before it (`<`)?
4. **Seed.** What must be true before index 0 works? (table below)
5. **Return.** What exactly is the answer at the end — and is it the
   original head or the new one?
6. **Edges.** Empty, one element, all equal, all negative, duplicates, target at
   position 0.
7. **Cost.** What am I charging per step, and what is amortized? A nested `while` is
   O(n) total only when each item enters and leaves the relevant structure at most once.

## Seeds and sentinels

A seed sets the initial algorithm state, often for the empty prefix or first window. A
sentinel is a placeholder node that makes changes at the head easier. Both help with
boundary cases, but for different reasons.

| Pattern | Seed | Without it |
|---|---|---|
| Prefix, `n+1` convention | `prefix[0] = 0` | `prefix[b+1] - prefix[a]` is off by one for `a = 0` |
| Exact subarray count | `counts[0] = 1` | subarrays starting at index 0 are never counted |
| Longest balanced (0 → −1) | `first[0] = -1` | a balanced prefix from the start loses 1 from its length |
| Fixed-window best | initialize `best` from the first window | starting `best` at 0 gives the wrong answer when every value is negative |
| Variable-size window | `left = 0` | the window has no defined starting position |
| Reverse a list | `prev = None` | it marks the new list's end; when `curr` reaches `None`, return `prev` |
| Delete the head (iterative surgery) | `dummy = ListNode(0, head)` | after deletion, return `dummy.next`, which may differ from the original head |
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
| Monotonic | O(n) amortized | O(n) stack, O(k) window deque | each index is pushed once and popped at most once |
| Tree DFS | O(n) | O(h) recursion, O(n) worst | one visit per node |

## Ten-second submit check

- [ ] Would the algorithm count an answer that starts at index 0? (seed table)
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

**Invariant (converge).** `left` and `right` are indexes (positions) in `nums`; they
mark the first and last positions still being checked. Everything outside the inclusive
range from `left` to `right` has already been ruled out. In a sorted list,
`nums[left]` is the smallest remaining value and
`nums[right]` is the largest. If their sum is too small, move `left` rightward; if
their sum is too large, move `right` leftward.

```python
def check_for_target(nums, target):
    left = 0
    right = len(nums) - 1

    while left < right:
        current_sum = nums[left] + nums[right]
        if current_sum == target:
            return True
        if current_sum > target:
            right -= 1
        else:
            left += 1

    return False
```

**Invariant (lockstep).** `subsequence_index` tracks the next character to find in
`subsequence`; `text_index` scans through `text`. Advance `subsequence_index` when the
characters match, and always advance `text_index` to keep searching.

```python
def is_subsequence(subsequence, text):
    subsequence_index = 0
    text_index = 0

    while subsequence_index < len(subsequence) and text_index < len(text):
        if subsequence[subsequence_index] == text[text_index]:
            subsequence_index += 1
        text_index += 1

    return subsequence_index == len(subsequence)
```

**Building an output array.** Pre-size `out = [0] * n` and keep a write index. Point it
the way the answer runs: forward for a merge (small → large), backward for sorted squares
(you discover large → small, the answer wants small → large). "Match write direction to
discovery order" is the whole rule.

**Your bites.** `i == len(s)` inside `range(len(s))` never fires (length is a count; the
last index is `len(s) - 1`). Reversing a word built from a slice using positions from the
original string can cause `IndexError` because the slice has its own indexes. Putting the
final segment of a merge inside the loop appends it repeatedly. Using `<` where `<=` is
needed can leave an unwritten position in sorted squares.

**Trace.** `nums = [1,2,4,6,8,9,14,15]`, `target = 13`. Start with `left = 0`
and `right = 7`: `1+15=16`, so move `right` to 6; `1+14=15`, move it to 5;
`1+9=10`, so move `left` to 1; `2+9=11`, move it to 2; `4+9=13` ✓. Each
step moves one pointer, so the loop is linear.

## §2 · Sliding window

**Signal.** The problem asks about a contiguous slice, and you can update its state
predictably when you add on the right or remove from the left. Common examples are a sum
of nonnegative numbers or a count of distinct characters. For a sum constraint, negative
numbers break the usual grow/shrink reasoning: removing one can increase the sum.

**Invariant.** In this longest-subarray example, after each `right` step and its shrinks,
the inclusive window from `left` through `right` has sum at most `k`. `left` only moves
forward: with nonnegative numbers, once a start makes the sum too large, extending that
window cannot make it valid again.

```python
def longest_subarray_with_sum_at_most_k(nums, k):
    left = 0
    current_sum = 0
    best_length = 0

    for right in range(len(nums)):
        current_sum += nums[right]          # 1. add the new value
        while current_sum > k:              # 2. shrink until valid
            current_sum -= nums[left]
            left += 1
        best_length = max(best_length, right - left + 1)  # 3. use the window

    return best_length
```

- **Count** of valid subarrays: add `right - left + 1` for each `right`; every start
  between `left` and `right` gives one valid subarray ending there, when every suffix of
  the current window also satisfies the constraint. Accumulate with `+=`, not `max`.
- **Exactly `k` distinct values:** count ranges with at most `k` distinct values, then
  subtract the count with at most `k-1`. In each counting pass, add
  `right - left + 1` after shrinking; the code in §5 instead tracks the longest window.
- **Fixed size `k`**: when the window moves right one position, add the new rightmost
  number and subtract the number that just fell off the left. Build the first window once;
  start the best sum from that first window (important when all values are negative).
- **Max average, fixed k**: same `k` every time, so max sum ⇔ max average. Divide once
  at the end.

**Why it's linear.** `right` advances `n` times; `left` advances at most `n` times in
total. So although one step can shrink several times, all shrinking across the loop is
O(n), making the whole scan O(n).

**Your bites.** Re-summing the window each step (O(n·k)). Forgetting the removal in the
fixed-size version. `nums[i] == '0'` on `[1,0,1]` — compare to the type you actually
have. Count problems updating `max(length)` instead of accumulating. `k <= 1` with a
product constraint (no valid window of positives exists).

**Trace.** `[3,2,1,3,1,1]`, sum ≤ 5: `[3]`→`[3,2]`(5)→`[3,2,1]`(6) shrink→`[2,1]`→…
The leading `3` never comes back, because any extension of it only grows the sum.

## §3 · Prefix sums

**Signal.** Many range sums, "sum of a slice", a split point, or negatives that rule out
a window. One build, then O(1) per range.

**Invariant.** A prefix sum stores the sum up to a position, so subtracting two prefix
sums removes the part before the range you want. The range endpoints below are inclusive.
Two conventions are common; pick one and stay in it:

| Convention | Shape | Sum of `a[i..j]` |
|---|---|---|
| **Through `i`** | `prefix[i] = sum(a[0..i])`, length `n` | `prefix[j] - prefix[i-1]`, special-case `i == 0` |
| **Before `i`** (bookmarks) | `prefix[i] = sum(a[0..i-1])`, length `n+1` | `prefix[j+1] - prefix[i]`, no special case |

The code below uses the **before `i`** convention.

```python
class Solution:
    def getAverages(self, nums: list[int], k: int) -> list[int]:
        n = len(nums)
        averages = [-1] * n
        if k == 0:
            return nums[:]

        # prefix[i] is the sum of nums before index i.
        prefix = [0] * (n + 1)
        for i in range(n):
            prefix[i + 1] = prefix[i] + nums[i]

        window_size = 2 * k + 1
        for center in range(k, n - k):
            left = center - k
            right = center + k
            total = prefix[right + 1] - prefix[left]
            averages[center] = total // window_size

        return averages
```

**Space trick.** If you only need one split scan, keep a `left_sum` as you move across
the list and compute `right_sum = total_sum - left_sum`, where `total_sum` is computed
once. This avoids storing every prefix and uses O(1) extra space.

**Your bites.** `2k` instead of `2k+1` (the window includes the centre). Appending into
an already `[-1] * n` list. Dividing each element instead of the window sum. A
`k < n`-style guard that crashes. Building the prefix and then re-summing the range
anyway — the classic "did the work, didn't use it".

**Trace.** `[5,2,1,6,3,8]` → `prefix = [0,5,7,8,14,17,25]`. The inclusive range
from index 2 to index 4 is `1+6+3 = 10`; `prefix[5] - prefix[2] = 17 - 7 = 10`.
The `+1` includes the value at the right endpoint.

## §4 · Hashing

**Signal.** "Have I seen this?", frequency, grouping by a property, or an inner
`x in list` that would make the loop quadratic.

**Invariant.** A map answers exactly **one** question. Write that question down before
coding — "losses per player", "first index of this balance", "max value for this digit
sum". Every bug in this chapter came from the map answering a *different* question than
the one being asked.

```python
from collections import defaultdict

numbers = [2, 2, 5]
seen = set()                 # use when only existence matters
counts = defaultdict(int)    # a missing count starts at 0

for number in numbers:
    seen.add(number)
    counts[number] += 1

# seen is {2, 5}; counts is {2: 2, 5: 1}
```

If you use `counts[key] += 1`, a plain `{}` raises `KeyError` for a new key. Use
`defaultdict(int)` or initialize the key explicitly. A missing lookup in
`defaultdict(int)` also creates the key with value 0.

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

**Invariant (exact sum).** After reading each number, `current_sum` is the prefix sum
through that number. Any earlier prefix equal to `current_sum - k` marks a subarray ending
here whose sum is `k`. Store **prefix sum → number of times it has appeared**; the count
for `current_sum - k` is how many new subarrays end here.

```python
from collections import defaultdict

class Solution:
    def subarraySum(self, nums: list[int], k: int) -> int:
        counts = defaultdict(int)
        counts[0] = 1  # empty prefix: counts subarrays starting at index 0
        current_sum = 0
        answer = 0

        for number in nums:
            current_sum += number
            answer += counts[current_sum - k]
            counts[current_sum] += 1

        return answer
```

**Invariant (longest, equal 0s and 1s).** For a binary array, treat `0` as −1 and `1`
as +1. Equal counts make the running balance repeat; the two equal-balance positions
bound a subarray with the same number of 0s and 1s. Since we want the longest length,
keep the **earliest** index for each balance.

```python
from collections import defaultdict

class Solution:
    def findMaxLength(self, nums: list[int]) -> int:
        first_index = defaultdict(int)
        first_index[0] = -1  # empty prefix sits before index 0
        balance = 0
        best_length = 0

        for index in range(len(nums)):
            if nums[index] == 1:
                balance += 1
            else:
                balance -= 1

            if balance in first_index:
                best_length = max(best_length, index - first_index[balance])
            else:
                first_index[balance] = index

        return best_length
```

**At most k distinct** — window. Delete a key when its count reaches 0 so the map
contains only values still present in the current window; then `len(counts)` is the
number of distinct values:

```python
from collections import defaultdict

def find_longest_substring(text, k):
    counts = defaultdict(int)
    left = 0
    best_length = 0

    for right in range(len(text)):
        counts[text[right]] += 1
        while len(counts) > k:
            counts[text[left]] -= 1
            if counts[text[left]] == 0:
                del counts[text[left]]
            left += 1

        best_length = max(best_length, right - left + 1)

    return best_length
```

**Your bites.** Missing `counts[0] = 1` means subarrays starting at index 0 are missed.
For the balanced-array problem, missing `first_index[0] = -1` loses a balanced prefix.
Update the running sum, look up the needed earlier prefix, then record the current prefix
in that order. Record `current_sum`, not `current_sum - k`. With `defaultdict(int)`, a
missing lookup creates a key with value 0; use `balance in first_index` when checking
whether a balance has been seen. Do not overwrite its earliest index. A frequency map
must answer the question you need (for example, losses only—not every match appearance).

**Trace.** `[1,2,1,2,1]`, k = 3 → `current_sum` runs 1, 3, 4, 6, 7;
`current_sum−k` = −2, 0, 1, 3, 4;
hits on 0, 1, 3, 4 → **4** subarrays. The first hit exists only because of the seed.

## §6 · Linked lists: reversal and local surgery

**Signal.** "Reverse", "swap in pairs", "remove", "merge", "splice". The work is
rewiring `next`, never shifting values.

**Invariant (reverse).** Think **two lanes**, not one line. `prev` is the front of the
**new** chain (already reversed); `curr` is the front of the **old** chain. Each pass
moves one node from old to new.

The problem provides `ListNode`. In the type annotation, `ListNode | None` means the
argument or return value may be a node or `None`.

```python
from __future__ import annotations

class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        prev = None
        curr = head
        while curr:
            next_node = curr.next
            curr.next = prev
            prev = curr
            curr = next_node
        return prev
```

For each node, save its old `next` before changing the link; point it back to `prev`;
then move `prev` and `curr` forward. `while curr:` is the **reversal** guard — a
one-node list still qualifies. When `curr` reaches `None`, `prev` is the new head.

**Invariant (pair swap, recursive version).** The base case returns a list with fewer than
two nodes unchanged. Otherwise, first swap the list after the current pair. The old second
node becomes the new front; link it to the old first node, then link that first node to the
swapped remainder. This is the same version as the worked course example:

```python
from __future__ import annotations

class Solution:
    def swapPairs(self, head: ListNode | None) -> ListNode | None:
        if head is None or head.next is None:
            return head

        remaining_swapped = self.swapPairs(head.next.next)
        new_first = head.next
        new_first.next = head
        head.next = remaining_swapped
        return new_first
```

**Your bites.** Flipping before saving the rest (unreachable suffix). Declaring
`prev`/`curr` and leaving the body empty. Mixing `head` into the reverse body
(`next_node = head.next`), so the walker never leaves the first node. Using the
pair-swap guard (`head and head.next`) for plain reversal means the final node is never
processed. In pair swapping, forgetting to connect the first node to the recursively
swapped remainder loses the rest of the list. Advancing after a delete can leave one
duplicate behind. Always return the new head. A saved original head and a sentinel node
are different tools: a saved head remembers the original list; a sentinel gives an
operation a node before the head. In "reverse between positions", `left` and `right` are
positions, so the walker must move on every step, including before `left`.

**Reverse trace.** Start with `prev = None`, `curr = 1→2→3`. Save `2`, point `1` to
`None`, then advance. Next save `3`, point `2` to `1`; finally point `3` to `2`.
`curr` is now `None`, and `prev` points to `3→2→1`.

**Pair-swap trace.** For `1→2→3→4`, the recursive call first turns `3→4` into `4→3`.
Then link `2→1→4→3` and return `2` as the new head.

## §7 · Fast and slow pointers

**Signal.** Unknown length + middle / cycle / kth-from-end, in O(1) space.

**Invariant.** In each loop iteration, `slow` moves one node and `fast` moves two. On a
finite list, when `fast` reaches the end, `slow` is at the middle. In a cycle, `fast`
gains one node on `slow` per iteration until they meet.

```python
from __future__ import annotations

class Solution:
    def middleNode(self, head: ListNode | None) -> ListNode | None:
        slow = head
        fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        return slow
```

For `[1,2,3,4]`, both start at `1`; after one iteration `slow` is at `2` and `fast` at
`3`; after the next, `slow` is at `3` and `fast` is `None`. This version returns the
second middle for an even-length list.

**Bites.** Check both `fast` and `fast.next` before reading `fast.next.next`. A meeting
means a cycle only when cycle detection is the task; on an ordinary list the pointers
don't meet at the middle. For kth-from-end, first move `fast` ahead by `k` nodes, then
move both pointers together.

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

For this problem, assume the input contains only `()[]{}`.

```python
class Solution:
    def isValid(self, s: str) -> bool:
        matching = {"(": ")", "[": "]", "{": "}"}
        stack = []

        for character in s:
            if character in matching:
                stack.append(character)
            else:
                if not stack:
                    return False

                previous_opening = stack.pop()
                if matching[previous_opening] != character:
                    return False

        return not stack
```

```python
class Solution:
    def makeGood(self, s: str) -> str:
        stack = []

        for character in s:
            if (
                stack
                and stack[-1] != character
                and stack[-1].lower() == character.lower()
            ):
                stack.pop()
            else:
                stack.append(character)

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

queue = deque([1, 2, 3])
queue.append(4)              # add at the back
first_in_line = queue[0]     # inspect the front
removed = queue.popleft()    # remove from the front in O(1)
```

```python
from collections import deque

class RecentCounter:
    def __init__(self):
        self.queue = deque()

    def ping(self, t: int) -> int:
        while self.queue and self.queue[0] < t - 3000:
            self.queue.popleft()

        self.queue.append(t)
        return len(self.queue)
```

**Moving average**: keep `total` and the window on `self`; append once, evict if over
size, then divide by *what is actually held* (`len(self.queue)`), not by the requested size.

```python
from collections import deque

class MovingAverage:
    def __init__(self, size: int):
        self.queue = deque()
        self.size = size
        self.total = 0

    def next(self, val: int) -> float:
        self.queue.append(val)
        self.total += val
        if len(self.queue) > self.size:
            self.total -= self.queue.popleft()
        return self.total / len(self.queue)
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

In the table, `num` is the current value being processed. The pop condition determines
which values remain on the stack:

| Pop while | Kept order | Equal elements |
|---|---|---|
| `stack[-1] < num` | non-increasing | survive |
| `stack[-1] <= num` | strictly decreasing | discarded |
| `stack[-1] > num` | non-decreasing | survive |
| `stack[-1] >= num` | strictly increasing | discarded |

**Same data structure, three different jobs — notice where each answer comes from.**

Daily Temperatures keeps indices of days still waiting for a warmer day. Today's
temperature pops and answers every earlier day it is warmer than:

```python
# next greater (Daily Temperatures): the current item ANSWERS the ones it pops
class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        stack = []
        answer = [0] * len(temperatures)

        for current_day in range(len(temperatures)):
            while (
                stack
                and temperatures[stack[-1]] < temperatures[current_day]
            ):
                previous_day = stack.pop()
                answer[previous_day] = current_day - previous_day
            stack.append(current_day)

        return answer
```

```python
# Previous Warmer Days keeps possible answers; after popping, the top is the
# nearest earlier day that was strictly warmer.
class Solution:
    def previousWarmerDays(self, temperatures: list[int]) -> list[int]:
        stack = []
        answer = [0] * len(temperatures)

        for current_day in range(len(temperatures)):
            while (
                stack
                and temperatures[stack[-1]] <= temperatures[current_day]
            ):
                stack.pop()
            if stack:
                answer[current_day] = current_day - stack[-1]
            stack.append(current_day)

        return answer
```

```python
# The deque stores indices. Remove dominated values, add the current index,
# expire the old front, then read the maximum from the front.
from collections import deque

class Solution:
    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:
        answer = []
        queue = deque()

        for index in range(len(nums)):
            # The current value dominates smaller values at the back.
            while queue and nums[index] > nums[queue[-1]]:
                queue.pop()

            queue.append(index)

            # The front index has just fallen outside the current window.
            if queue[0] + k == index:
                queue.popleft()

            if index >= k - 1:
                answer.append(nums[queue[0]])

        return answer
```

**Why O(n).** Each index is pushed once and popped at most once. The nested `while` is
amortized, not quadratic — that is the sentence to say out loud, not "you only go through
n elements".

**Bites.** For next-greater-to-the-right, pop while the current value is greater than the
top; popping while the top is greater removes the wrong candidates. In a sliding maximum,
remove expired indices before reading the front, or the maximum may be outside the window.
A max-and-min window needs two deques, one for each end of the range. Store indices when
the answer is a distance.

**Trace.** `[40,35,32,37,50]` → answers `[4,2,1,1,0]`: at 37, both 32 and 35 pop in one
step. That double resolve is exactly why it beats brute force.

## §11 · Binary tree DFS

**Signal.** A `TreeNode` root; "root to leaf"; "answer at this node = combine the
children's answers"; subtree properties.

**Invariant.** A subtree **is** a tree, so the method must work when called on any
subtree. Check the empty-node base case, then call the same method on the children.
Preorder, inorder, and postorder only change when the current node's value is used.

The examples below use the same `Solution` methods as the course files. The problem
provides the `TreeNode` definition.

**Maximum depth:** get both child depths, then add one for the current node.

```python
class Solution:
    def maxDepth(self, root):
        if not root:
            return 0

        left_depth = self.maxDepth(root.left)
        right_depth = self.maxDepth(root.right)
        return max(left_depth, right_depth) + 1
```

**Path Sum:** only a leaf can complete a root-to-leaf path.

```python
class Solution:
    def hasPathSum(self, root, targetSum):
        def find_path_sum(node, sum_before_node):
            if not node:
                return False

            if not node.left and not node.right:
                return sum_before_node + node.val == targetSum

            sum_through_node = sum_before_node + node.val
            left_has_path = find_path_sum(node.left, sum_through_node)
            right_has_path = find_path_sum(node.right, sum_through_node)
            return left_has_path or right_has_path

        return find_path_sum(root, 0)
```

**Minimum depth:** if a node has only one child, follow that child; the missing side
does not form a path to a leaf.

```python
class Solution:
    def minDepth(self, root):
        if not root:
            return 0

        if not root.left and not root.right:
            return 1

        if not root.left:
            return self.minDepth(root.right) + 1
        if not root.right:
            return self.minDepth(root.left) + 1

        left_depth = self.minDepth(root.left)
        right_depth = self.minDepth(root.right)
        return min(left_depth, right_depth) + 1
```

**Same Tree:** both nodes must be empty together, have equal values, and have matching
left and right subtrees.

```python
class Solution:
    def isSameTree(self, p, q):
        if p is None and q is None:
            return True
        if p is None or q is None:
            return False
        if p.val != q.val:
            return False

        left_subtrees_match = self.isSameTree(p.left, q.left)
        right_subtrees_match = self.isSameTree(p.right, q.right)
        return left_subtrees_match and right_subtrees_match
```

**Lowest Common Ancestor:** return a found node upward; if both sides return a node, the
current root is their lowest common ancestor.

```python
class Solution:
    def lowestCommonAncestor(self, root, p, q):
        if root is None:
            return None
        if root is p or root is q:
            return root

        left_result = self.lowestCommonAncestor(root.left, p, q)
        right_result = self.lowestCommonAncestor(root.right, p, q)
        if left_result and right_result:
            return root
        if left_result:
            return left_result
        return right_result
```

**Bites.** Reading `.val` before the `None` check. A "leaf" test that only checks one
child. Blind `min(left, right)` for minimum depth — a node with one child must follow
that child, not compare against 0. Mutating a shared path/max instead of passing a new
value down. Iterative DFS: pushing children without the updated state. Calling `dfs` with
the wrong argument (root vs node) — the crash that killed the Min Depth attempt.

---

# Part 2 · Common bug patterns

| # | Bug | Looks like | 5-second fix |
|---|---|---|---|
| 1 | **Missing seed** | right on examples, wrong when the answer starts at index 0, or all-negative | check the seed table in Part 0 |
| 2 | **Off-by-one at a boundary** | `2k` vs `2k+1`, `right-left`, `len` vs `len-1`, `<` vs `<=` | write the last index explicitly, then the loop bound |
| 3 | **Wrong thing in the container** | storing `curr - k` instead of `curr`; counting appearances instead of losses | say the map's question in one sentence |
| 4 | **Pointer role drift** | `head` used where `curr` belongs; pair-swap guard in a reversal; loop variable shadowing the dict | say each pointer's role in words before the body |
| 5 | **Wrong container type** | `{}` where `defaultdict` is needed; set where counts are needed; list as a queue | "values or just existence?" |
| 6 | **Type mismatch** | `nums[i] == '0'` on ints; character vs boolean; `!` for `not` | print the type once |
| 7 | **Wrong index domain** | indexing a set; indexing `matches` by position; word-sized list with string positions | ask "is this a position or a value?" |
| 8 | **A path that skips the state update** | append or pointer advance happens only on one branch; the loop may stall or skip items | trace the branch that *doesn't* fire |

Two process mistakes make these harder to catch:

- **No trace.** Walk through one tiny input and one edge case before deciding the code
  works; this often exposes boundary and update-order mistakes.
- **Invariant missing.** Passing examples without being able to explain why the updates
  are safe makes it harder to recognize or adapt the pattern in a new problem.

---

# Part 3 · Apply a pattern to a new problem

1. Restate what the problem asks for, including whether it is about a contiguous range,
   individual values, or nodes.
2. Name a likely pattern and the clue that points to it. Do not choose from a keyword
   alone; check that the pattern's requirements fit the input.
3. State the invariant: what is true about the data after each step?
4. Name each variable's role and identify the starting state, loop guard, and return value.
5. Trace a small example and an edge case. Explain why each update keeps the invariant true.
6. State the time and space costs, including why any repeated `while` loop is amortized.

---

# Part 4 · Patterns to learn next

After the patterns in this manual feel familiar, add new patterns one at a time. This is
a suggested order, not a checklist to memorize all at once.

| # | Topic | The signal that sends you there | Why now |
|---|---|---|---|
| 1 | **Tree BFS / level order** | "level by level", "right side view", shortest path by levels | uses a queue to process one depth at a time |
| 2 | **Graphs: DFS/BFS + adjacency** | grid, "number of islands", "connected", shortest path in steps | model the input as nodes and edges; track visited nodes |
| 3 | **Binary search** | sorted + "find", "minimum capacity that works", "kth smallest" | sorted search takes O(log n); answer-space search needs a monotone yes/no check |
| 4 | **Heaps / top-k** | "k largest", "k closest", merge k lists, running median | efficiently keeps the smallest or largest candidates |
| 5 | **Intervals** | "merge", "overlap", "meeting rooms" | sort by an endpoint, then scan and merge overlaps |
| 6 | **Backtracking** | "all combinations / permutations / subsets", "generate" | subsets and permutations, with pruning |
| 7 | **DP 1-D** | "number of ways", "min cost", overlapping subproblems | the hard wall — start with climbing stairs / house robber / coin change |
| 8 | **DP 2-D / grid** | two strings, edit distance, grid paths | builds directly on 1-D |
| 9 | **Tries** | "prefix", autocomplete, word search | stores shared prefixes to support prefix queries |
| 10 | **Greedy + bit tricks** | local choice is provably safe; XOR / single-number | learn from the problem's proof and bit properties |

**A useful standard per pattern:** recognize a problem where it fits, explain the
invariant, trace a representative example, and implement the basic version. Speed comes
after those steps are reliable.

**Weekly shape that works with your log:** 3 new problems in the current pattern
(*notes open before the stub, shut after*) → 2 cold revisits from `MISTAKES.md` → 1
problem from an older chapter, cold. Log only what goes wrong; clean solves write
nothing.

---

# Part 5 · Drills

**A · Say the invariant (cover the right column).**

| Pattern | The sentence |
|---|---|
| Sliding window | for the longest-valid-window example, `[left, right]` is valid after shrinking |
| Prefix sum | `prefix[right+1] - prefix[left]` gives the inclusive range sum |
| Exact subarray count | each earlier prefix equal to `current_sum - k` starts a matching subarray |
| Longest balanced | equal counts → the balance repeats; keep its earliest index |
| Reverse a list | `prev` starts the reversed chain; `curr` starts the part not yet reversed |
| Stack (cancel) | the stack is the fully reduced form of the prefix |
| Queue (expiring) | the deque holds exactly the live set |
| Monotonic | the container stays sorted; a dominated item is dead forever |
| Tree DFS | solve each subtree; pass state down or combine child answers, as the problem requires |

**B · Rebuild the idea, then run the trace.** Do not memorize code line-for-line. Start by
naming the pattern and invariant; then explain what each update does before writing code.

1. Reverse a linked list (four lines, in order, plus the return).
2. Swap nodes in pairs (recursive version).
3. Daily Temperatures (indices, non-increasing).
4. Sliding-window maximum (evict dominated indices → push → expire front → read).
5. Subarray Sum Equals K (seed, add, update).
6. Longest balanced binary subarray (0 → −1, seed, earliest index).
7. Minimum depth of a binary tree (the one-child trap).
8. Valid Parentheses (matching map, empty guard, final check).

**C · The 60-second pre-flight.**

> Pattern: ____. Invariant: ____. Seed: ____. Guard: ____. Return: ____.
> Edge case that would break it: ____. Time/space: ____.

If any blank is hard to fill, that's the page to re-read — not another problem.
