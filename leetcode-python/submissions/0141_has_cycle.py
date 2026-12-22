# Original Python practice solution; LeetCode provides node types where needed.
from collections import Counter, defaultdict, deque

class Solution:
    def hasCycle(self, head):
        """LC 141 — Floyd slow/fast pointers; O(n) time, O(1) space."""
        slow = fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            if slow is fast:  # Compare object identity, not stored values.
                return True
        return False
