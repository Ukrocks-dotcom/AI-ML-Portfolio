# Original Python practice solution; LeetCode provides node types where needed.
from collections import Counter, defaultdict, deque

class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        """LC 238 — prefix and suffix products; O(n) time, O(1) extra space."""
        out = [1] * len(nums)
        prefix = 1
        for i, n in enumerate(nums):
            out[i] = prefix
            prefix *= n
        suffix = 1
        for i in range(len(nums) - 1, -1, -1):
            out[i] *= suffix
            suffix *= nums[i]
        return out
