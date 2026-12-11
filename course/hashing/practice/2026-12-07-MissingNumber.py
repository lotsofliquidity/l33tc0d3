"""
Problem: Missing Number (LeetCode 268)
Chapter: Hashing
Source: cold revisit — entry #8, Revisit due 2026-12-07

Given an array nums containing n distinct numbers in the range [0, n], return
the only number in the range that is missing from the array.

Example 1:
  Input: nums = [3, 0, 1]
  Output: 2

Example 2:
  Input: nums = [0, 1]
  Output: 2

Example 3:
  Input: nums = [9, 6, 4, 2, 3, 5, 7, 0, 1]
  Output: 8

Constraints:
  n == nums.length
  1 <= n <= 10^4
  0 <= nums[i] <= n
  All the numbers of nums are unique.
"""


class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        seen = set(nums)
        # 3, 0, 1
        for i in range(len(nums) + 1): # 4
            # 
            if i not in seen:
                return i
        return 0


if __name__ == "__main__":
    sol = Solution()
    print(sol.missingNumber([3, 0, 1]))                    # expected: 2
    print(sol.missingNumber([0, 1]))                       # expected: 2
    print(sol.missingNumber([9, 6, 4, 2, 3, 5, 7, 0, 1]))  # expected: 8
    print(sol.missingNumber([1, 2, 3]))                    # expected: 0
    print("==========")
    print(range(len([1, 2, 3]) + 1))
    print(range(len([1, 2, 3])))
