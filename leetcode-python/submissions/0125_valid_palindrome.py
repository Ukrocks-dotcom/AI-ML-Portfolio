# Original Python practice solution; LeetCode provides node types where needed.
from collections import Counter, defaultdict, deque

class Solution:
    def isPalindrome(self, s: str) -> bool:
        """LC 125 — ignore non-ASCII-alphanumeric characters; O(n) time, O(1) extra space."""
        left, right = 0, len(s) - 1
        while left < right:
            if not (s[left].isascii() and s[left].isalnum()):
                left += 1
            elif not (s[right].isascii() and s[right].isalnum()):
                right -= 1
            elif s[left].lower() != s[right].lower():
                return False
            else:
                left += 1
                right -= 1
        return True
