"""
Problem: Swap Nodes in Pairs (LeetCode 24)
Chapter: Linked Lists / reversing a linked list
Source: course article walkthrough; recursive version chosen in session
        2026-12-07.

Companion file: ../practice/2026-10-09-SwapNodesInPairs.py is the attempt.

Idea: recursively swap the list after the current pair, then relink A -> B
      into B -> A and attach A to the already-swapped remainder. A list with
      zero or one node is the base case. The recursion uses O(n) call-stack
      space.

Example 1:
  Input: head = [1,2,3,4]
  Output: [2,1,4,3]
Example 2:
  Input: head = []
  Output: []
Example 3:
  Input: head = [1]
  Output: [1]
Example 4:
  Input: head = [1,2,3,4,5,6]
  Output: [2,1,4,3,6,5]
"""

from __future__ import annotations

import sys
from pathlib import Path

_CHAPTER = next(p for p in Path(__file__).resolve().parents if (p / "linked_list.py").exists())
sys.path.append(str(_CHAPTER))

from linked_list import ListNode, build, to_list


class Solution:
    def swapPairs(self, head: ListNode | None) -> ListNode | None:
        if head is None or head.next is None:
            return head

        remaining_swapped = self.swapPairs(head.next.next)
        new_first = head.next
        new_first.next = head
        head.next = remaining_swapped
        return new_first


if __name__ == "__main__":
    sol = Solution()
    print(to_list(sol.swapPairs(build([1, 2, 3, 4]))))        # [2, 1, 4, 3]
    print(to_list(sol.swapPairs(build([]))))                  # []
    print(to_list(sol.swapPairs(build([1]))))                 # [1]
    print(to_list(sol.swapPairs(build([1, 2, 3, 4, 5, 6]))))  # [2, 1, 4, 3, 6, 5]
