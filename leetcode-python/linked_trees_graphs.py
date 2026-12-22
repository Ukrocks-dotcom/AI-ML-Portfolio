"""Linked lists, trees, and BFS/DFS graph traversal."""
from collections import deque
from dataclasses import dataclass
from typing import Optional


@dataclass(eq=False)
class ListNode:
    val: int = 0
    next: Optional["ListNode"] = None


@dataclass(eq=False)
class TreeNode:
    val: int = 0
    left: Optional["TreeNode"] = None
    right: Optional["TreeNode"] = None


def reverse_list(head):
    """LC 206 — redirect each next pointer; O(n) time, O(1) space."""
    prev = None
    current = head
    while current:
        following = current.next  # Save remainder before overwriting next.
        current.next = prev
        prev = current
        current = following
    return prev


def merge_lists(a, b):
    """LC 21 — merge sorted lists by relinking; O(n+m) time, O(1) space."""
    dummy = tail = ListNode()
    while a and b:
        if a.val <= b.val:
            tail.next, a = a, a.next
        else:
            tail.next, b = b, b.next
        tail = tail.next
    tail.next = a or b
    return dummy.next


def has_cycle(head):
    """LC 141 — Floyd slow/fast pointers; O(n) time, O(1) space."""
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:  # Compare object identity, not stored values.
            return True
    return False


def max_depth(root):
    """LC 104 — iterative DFS; O(n) time, O(h) stack."""
    if root is None:
        return 0
    best = 0
    stack = [(root, 1)]
    while stack:
        node, depth = stack.pop()
        best = max(best, depth)
        if node.left:
            stack.append((node.left, depth+1))
        if node.right:
            stack.append((node.right, depth+1))
    return best


def invert_tree(root):
    """LC 226 — iterative DFS swaps children; O(n) time, O(h) stack."""
    if root is None:
        return None
    stack = [root]
    while stack:
        node = stack.pop()
        node.left, node.right = node.right, node.left
        if node.left:
            stack.append(node.left)
        if node.right:
            stack.append(node.right)
    return root


def level_order(root):
    """LC 102 — breadth-first search with a deque; O(n) time/space."""
    if root is None:
        return []
    queue = deque([root])
    result = []
    while queue:
        level = []
        for _ in range(len(queue)):
            node = queue.popleft()
            level.append(node.val)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        result.append(level)
    return result


def num_islands(grid: list[list[str]]) -> int:
    """LC 200 — iterative DFS across land cells; O(rows*cols) time/space."""
    if not grid or not grid[0]:
        return 0
    rows, cols = len(grid), len(grid[0])
    seen = set()
    count = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] != "1" or (r,c) in seen:
                continue
            count += 1
            stack = [(r,c)]
            seen.add((r,c))
            while stack:
                i,j = stack.pop()
                for x,y in ((i+1,j),(i-1,j),(i,j+1),(i,j-1)):
                    if 0 <= x < rows and 0 <= y < cols and grid[x][y] == "1" and (x,y) not in seen:
                        seen.add((x,y))  # Mark upon pushing to prevent duplicates.
                        stack.append((x,y))
    return count
