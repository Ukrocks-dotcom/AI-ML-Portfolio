# Original Python practice solution; LeetCode provides node types where needed.
from collections import Counter, defaultdict, deque

class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        """LC 167 — two pointers on sorted input; O(n) time, O(1) space."""
        left, right = 0, len(numbers)-1
        while left < right:
            value = numbers[left] + numbers[right]
            if value == target:
                return [left+1, right+1]  # LeetCode 167 uses 1-based indices.
            if value < target:
                left += 1
            else:
                right -= 1
        return []
