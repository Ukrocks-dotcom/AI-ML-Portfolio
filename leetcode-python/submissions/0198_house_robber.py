# Original Python practice solution; LeetCode provides node types where needed.
from collections import Counter, defaultdict, deque

class Solution:
    def rob(self, nums: list[int]) -> int:
        """LC 198 — take current plus non-adjacent best, or skip; O(n), O(1)."""
        prev2 = prev1 = 0
        for cash in nums:
            current = max(prev1, prev2+cash)
            prev2, prev1 = prev1, current
        return prev1
