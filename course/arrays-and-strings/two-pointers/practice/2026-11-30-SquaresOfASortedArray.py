"""
Problem: Squares of a Sorted Array (LeetCode 977)
Chapter: Arrays and strings / two pointers
Source: coming-back warm-up re-solve (REFERENCE.md Part 0) — closed entry #1

Given an integer array nums sorted in non-decreasing order, return an array of
the squares of each number sorted in non-decreasing order.

Example 1:
  Input: nums = [-4, -1, 0, 3, 10]
  Output: [0, 1, 9, 16, 100]

Example 2:
  Input: nums = [-7, -3, 2, 3, 11]
  Output: [4, 9, 9, 49, 121]

Constraints:
  1 <= nums.length <= 10^4
  -10^4 <= nums[i] <= 10^4
  nums is sorted in non-decreasing order.
"""


def sortedSquares(nums):
    left = 0
    right = len(nums) - 1
    index = len(nums) - 1
    squaredNums = [0] * len(nums)

    while left <= right:
        leftEl = nums[left] ** 2
        rightEl = nums[right] ** 2

        # l = 16
        # r = 12
        if leftEl < rightEl:
          squaredNums[index] = rightEl
          right = right - 1
          # [0, 0, 0, 0, 100]

        else:
            squaredNums[index] = leftEl
            left = left + 1

        index -= 1

    return squaredNums
            




if __name__ == "__main__":
    print(sortedSquares([-4, -1, 0, 3, 10]))
    # expected: [0, 1, 9, 16, 100]
    print(sortedSquares([-7, -3, 2, 3, 11]))
    # expected: [4, 9, 9, 49, 121]
