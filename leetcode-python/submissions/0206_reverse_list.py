# Original Python practice solution; LeetCode provides node types where needed.
from collections import Counter, defaultdict, deque

class Solution:
    def reverseList(self, head):
        """LC 206 — redirect each next pointer; O(n) time, O(1) space."""
        prev = None
        current = head
        while current:
            following = current.next  # Save remainder before overwriting next.
            current.next = prev
            prev = current
            current = following
        return prev
