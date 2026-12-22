# Original Python practice solution; LeetCode provides node types where needed.
from collections import Counter, defaultdict, deque

class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        """LC 217 — set removes repeated elements; O(n) time/space."""
        return len(set(nums)) != len(nums)
