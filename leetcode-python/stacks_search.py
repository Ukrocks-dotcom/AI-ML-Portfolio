"""Stacks and binary search."""
def valid_parentheses(s: str) -> bool:
    """LC 20 — stack matches closing brackets; O(n) time/space."""
    stack = []
    pair = {")": "(", "]": "[", "}": "{"}
    for ch in s:
        if ch in "([{":
            stack.append(ch)
        elif ch not in pair or not stack or stack.pop() != pair[ch]:
            return False
    return not stack


def daily_temperatures(temperatures: list[int]) -> list[int]:
    """LC 739 — monotonic stack of unresolved days; O(n) time/space."""
    out = [0] * len(temperatures)
    stack = []
    for i, temp in enumerate(temperatures):
        while stack and temp > temperatures[stack[-1]]:
            old = stack.pop()
            out[old] = i - old
        stack.append(i)
    return out


def binary_search(nums: list[int], target: int) -> int:
    """LC 704 — halve a sorted search interval; O(log n) time, O(1) space."""
    left, right = 0, len(nums)-1
    while left <= right:
        mid = (left+right)//2
        if nums[mid] == target:
            return mid
        if nums[mid] < target:
            left = mid+1
        else:
            right = mid-1
    return -1


def search_insert(nums: list[int], target: int) -> int:
    """LC 35 — lower-bound binary search; O(log n) time, O(1) space."""
    left, right = 0, len(nums)
    while left < right:
        mid = (left+right)//2
        if nums[mid] < target:
            left = mid+1
        else:
            right = mid
    return left


def search_rotated(nums: list[int], target: int) -> int:
    """LC 33 — rotated array with distinct elements; O(log n), O(1) space."""
    left, right = 0, len(nums)-1
    while left <= right:
        mid = (left+right)//2
        if nums[mid] == target:
            return mid
        if nums[left] <= nums[mid]:  # Left half is sorted.
            if nums[left] <= target < nums[mid]:
                right = mid-1
            else:
                left = mid+1
        else:  # Right half is sorted.
            if nums[mid] < target <= nums[right]:
                left = mid+1
            else:
                right = mid-1
    return -1
