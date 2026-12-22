# Original Python practice solution; LeetCode provides node types where needed.
from collections import Counter, defaultdict, deque

class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        """LC 121 — maintain smallest earlier price; O(n) time, O(1) space."""
        minimum = float("inf")
        best = 0
        for price in prices:
            minimum = min(minimum, price)
            best = max(best, price - minimum)
        return best
