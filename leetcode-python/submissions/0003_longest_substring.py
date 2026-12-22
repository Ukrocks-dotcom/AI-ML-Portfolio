# Original Python practice solution; LeetCode provides node types where needed.
from collections import Counter, defaultdict, deque

class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        """LC 3 — last-seen sliding window; O(n) time, O(k) space."""
        last_seen = {}
        left = best = 0
        for right, ch in enumerate(s):
            if ch in last_seen:
                left = max(left, last_seen[ch] + 1)
            last_seen[ch] = right
            best = max(best, right-left+1)
        return best
