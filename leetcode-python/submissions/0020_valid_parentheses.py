# Original Python practice solution; LeetCode provides node types where needed.
from collections import Counter, defaultdict, deque

class Solution:
    def isValid(self, s: str) -> bool:
        """LC 20 — stack matches closing brackets; O(n) time/space."""
        stack = []
        pair = {")": "(", "]": "[", "}": "{"}
        for ch in s:
            if ch in "([{":
                stack.append(ch)
            elif ch not in pair or not stack or stack.pop() != pair[ch]:
                return False
        return not stack
