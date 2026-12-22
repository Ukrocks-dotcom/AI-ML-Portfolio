"""Two pointers and sliding windows."""
def max_profit(prices: list[int]) -> int:
    """LC 121 — maintain smallest earlier price; O(n) time, O(1) space."""
    minimum = float("inf")
    best = 0
    for price in prices:
        minimum = min(minimum, price)
        best = max(best, price - minimum)
    return best


def valid_palindrome(s: str) -> bool:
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


def two_sum_sorted(numbers: list[int], target: int) -> list[int]:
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


def longest_substring(s: str) -> int:
    """LC 3 — last-seen sliding window; O(n) time, O(k) space."""
    last_seen = {}
    left = best = 0
    for right, ch in enumerate(s):
        if ch in last_seen:
            left = max(left, last_seen[ch] + 1)
        last_seen[ch] = right
        best = max(best, right-left+1)
    return best


def min_subarray_len(target: int, nums: list[int]) -> int:
    """LC 209 — positive integers and positive target; O(n) time, O(1) space."""
    left = total = 0
    best = len(nums) + 1
    for right, num in enumerate(nums):
        total += num
        while total >= target:
            best = min(best, right-left+1)
            total -= nums[left]
            left += 1
    return 0 if best == len(nums)+1 else best
