# Original Python practice solution; LeetCode provides node types where needed.
from collections import Counter, defaultdict, deque

class Solution:
    def climbStairs(self, n: int) -> int:
        """LC 70 — ways[i] = ways[i-1] + ways[i-2]; O(n) time, O(1) space."""
        a, b = 1, 1
        for _ in range(n):
            a, b = b, a+b
        return a
