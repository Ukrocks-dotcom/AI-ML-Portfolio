# Original Python practice solution; LeetCode provides node types where needed.
from collections import Counter, defaultdict, deque

class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        """LC 739 — monotonic stack of unresolved days; O(n) time/space."""
        out = [0] * len(temperatures)
        stack = []
        for i, temp in enumerate(temperatures):
            while stack and temp > temperatures[stack[-1]]:
                old = stack.pop()
                out[old] = i - old
            stack.append(i)
        return out
