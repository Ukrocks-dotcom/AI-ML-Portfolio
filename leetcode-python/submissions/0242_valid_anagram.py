# Original Python practice solution; LeetCode provides node types where needed.
from collections import Counter, defaultdict, deque

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        """LC 242 — compare character counts; O(n+m) time, O(k) space."""
        return Counter(s) == Counter(t)
