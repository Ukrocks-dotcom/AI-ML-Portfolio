# Original Python practice solution; LeetCode provides node types where needed.
from collections import Counter, defaultdict, deque

class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        """LC 209 — positive integers and positive target; O(n) time, O(1) space."""
        left = total = 0
        best = len(nums) + 1
        for right, num in enumerate(nums):
            total += num
            while total >= target:
                best = min(best, right-left+1)
                total -= nums[left]
                left += 1
        return 0 if best == len(nums)+1 else best
