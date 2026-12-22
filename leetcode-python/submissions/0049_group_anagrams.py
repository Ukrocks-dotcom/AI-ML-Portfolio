# Original Python practice solution; LeetCode provides node types where needed.
from collections import Counter, defaultdict, deque

class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        """LC 49 — sorted characters are the key; O(n*k*log k) time."""
        groups = defaultdict(list)
        for word in strs:
            key = "".join(sorted(word))  # Anagrams produce the same key.
            groups[key].append(word)
        return list(groups.values())
