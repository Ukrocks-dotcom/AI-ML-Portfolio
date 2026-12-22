# Original Python practice solution; LeetCode provides node types where needed.
from collections import Counter, defaultdict, deque

class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        """LC 1 — dictionary lookup; O(n) time, O(n) space."""
        seen = {}  # Map number to its earlier index.
        for i, num in enumerate(nums):
            need = target - num
            if need in seen:
                return [seen[need], i]
            seen[num] = i  # Record only AFTER checking to avoid reusing this index.
        return []
