# Original Python practice solution; LeetCode provides node types where needed.
from collections import Counter, defaultdict, deque

class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        """LC 35 — lower-bound binary search; O(log n) time, O(1) space."""
        left, right = 0, len(nums)
        while left < right:
            mid = (left+right)//2
            if nums[mid] < target:
                left = mid+1
            else:
                right = mid
        return left
