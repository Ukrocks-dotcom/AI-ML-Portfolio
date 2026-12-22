# LeetCode Python — interview practice
**26 original, readable solution implementations across core interview patterns**

This is an AI-assisted learning repository, not proof of LeetCode submissions or contest rankings. Each solution has a local `unittest` case, complexity notes, and an independently copyable LeetCode-style class in `submissions/`.

## Run tests
Python 3.11+; standard library only.

```bash
python -m unittest discover -s tests -v
```

## Study sequence

| ID | Problem | Method | Time | Auxiliary space |
|---:|---|---|---|---|
| 1 | [Two Sum](https://leetcode.com/problems/two-sum/) | Hash dictionary | O(n) | O(n) |
| 217 | [Contains Duplicate](https://leetcode.com/problems/contains-duplicate/) | Set | O(n) | O(n) |
| 242 | [Valid Anagram](https://leetcode.com/problems/valid-anagram/) | Counter | O(n+m) | O(k) |
| 49 | [Group Anagrams](https://leetcode.com/problems/group-anagrams/) | Sorted-string keys | O(nk log k) | O(nk) |
| 238 | [Product of Array Except Self](https://leetcode.com/problems/product-of-array-except-self/) | Prefix/suffix | O(n) | O(1) excluding result |
| 121 | [Best Time to Buy and Sell Stock](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/) | Running minimum | O(n) | O(1) |
| 125 | [Valid Palindrome](https://leetcode.com/problems/valid-palindrome/) | Two pointers | O(n) | O(1) |
| 167 | [Two Sum II](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/) | Two pointers | O(n) | O(1) |
| 3 | [Longest Substring Without Repeating Characters](https://leetcode.com/problems/longest-substring-without-repeating-characters/) | Sliding window | O(n) | O(k) |
| 209 | [Minimum Size Subarray Sum](https://leetcode.com/problems/minimum-size-subarray-sum/) | Sliding window | O(n) | O(1) |
| 20 | [Valid Parentheses](https://leetcode.com/problems/valid-parentheses/) | Stack | O(n) | O(n) |
| 739 | [Daily Temperatures](https://leetcode.com/problems/daily-temperatures/) | Monotonic stack | O(n) | O(n) |
| 704 | [Binary Search](https://leetcode.com/problems/binary-search/) | Binary search | O(log n) | O(1) |
| 35 | [Search Insert Position](https://leetcode.com/problems/search-insert-position/) | Lower bound | O(log n) | O(1) |
| 33 | [Search in Rotated Sorted Array](https://leetcode.com/problems/search-in-rotated-sorted-array/) | Modified binary search | O(log n) | O(1) |
| 206 | [Reverse Linked List](https://leetcode.com/problems/reverse-linked-list/) | Pointer rewiring | O(n) | O(1) |
| 21 | [Merge Two Sorted Lists](https://leetcode.com/problems/merge-two-sorted-lists/) | Dummy head | O(n+m) | O(1) |
| 141 | [Linked List Cycle](https://leetcode.com/problems/linked-list-cycle/) | Floyd pointers | O(n) | O(1) |
| 104 | [Maximum Depth of Binary Tree](https://leetcode.com/problems/maximum-depth-of-binary-tree/) | Iterative DFS | O(n) | O(h) |
| 226 | [Invert Binary Tree](https://leetcode.com/problems/invert-binary-tree/) | Iterative DFS | O(n) | O(h) |
| 102 | [Binary Tree Level Order Traversal](https://leetcode.com/problems/binary-tree-level-order-traversal/) | BFS, deque | O(n) | O(n) |
| 200 | [Number of Islands](https://leetcode.com/problems/number-of-islands/) | Iterative DFS | O(rows × cols) | O(rows × cols) |
| 70 | [Climbing Stairs](https://leetcode.com/problems/climbing-stairs/) | DP | O(n) | O(1) |
| 198 | [House Robber](https://leetcode.com/problems/house-robber/) | DP | O(n) | O(1) |
| 53 | [Maximum Subarray](https://leetcode.com/problems/maximum-subarray/) | Kadane | O(n) | O(1) |
| 322 | [Coin Change](https://leetcode.com/problems/coin-change/) | Bottom-up DP | O(amount × coins) | O(amount) |

n/m = input length, h = tree height, k = distinct characters (or max word length for grouping). Expected hash lookup is O(1). Space excludes required output unless noted.

## Learn the core syntax
- `for i, value in enumerate(nums)` gives the position and value.
- `seen = {}` creates a dictionary (use `set()` for an empty set).
- `if value in seen` tests membership efficiently on average.
- `stack.append(x)` pushes; `stack.pop()` removes the most recent item (LIFO).
- `deque.popleft()` removes the oldest item (FIFO).
- `left, right = 0, len(nums)-1` assigns two variables at once.
- `(left + right) // 2` gives the integer middle.
- `a, b = b, a+b` evaluates the right side before simultaneous assignment.

## How to use
First read the grouped source file and its tests, then close it and implement the algorithm yourself. Use the matching file in `submissions/` to compare against the expected judge method signature. For linked-list/tree problems, LeetCode provides node definitions. These implementations are locally tested; submissions to LeetCode have not been performed or verified.

See `LEARNING_GUIDE.md` for per-problem logic and examples.
