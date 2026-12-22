# Original Python practice solution; LeetCode provides node types where needed.
from collections import Counter, defaultdict, deque

class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        """LC 53 — Kadane algorithm; non-empty input; O(n) time, O(1) space."""
        best = current = nums[0]
        for i in range(1, len(nums)):
            n = nums[i]
            current = max(n, current+n)  # Start fresh or extend previous subarray.
            best = max(best, current)
        return best
