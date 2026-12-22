"""Arrays and hashing — original Python solutions for common LeetCode problems."""
from collections import Counter, defaultdict


def two_sum(nums: list[int], target: int) -> list[int]:
    """LC 1 — dictionary lookup; O(n) time, O(n) space."""
    seen = {}  # Map number to its earlier index.
    for i, num in enumerate(nums):
        need = target - num
        if need in seen:
            return [seen[need], i]
        seen[num] = i  # Record only AFTER checking to avoid reusing this index.
    return []


def contains_duplicate(nums: list[int]) -> bool:
    """LC 217 — set removes repeated elements; O(n) time/space."""
    return len(set(nums)) != len(nums)


def valid_anagram(s: str, t: str) -> bool:
    """LC 242 — compare character counts; O(n+m) time, O(k) space."""
    return Counter(s) == Counter(t)


def group_anagrams(strs: list[str]) -> list[list[str]]:
    """LC 49 — sorted characters are the key; O(n*k*log k) time."""
    groups = defaultdict(list)
    for word in strs:
        key = "".join(sorted(word))  # Anagrams produce the same key.
        groups[key].append(word)
    return list(groups.values())


def product_except_self(nums: list[int]) -> list[int]:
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
