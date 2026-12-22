# Each problem, in beginner language
For every problem: understand the input/output, data-structure property, then trace the code with paper and pencil.

| ID | Input → output example | Why this works |
|---:|---|---|
| 1 | [2,7,11], 9 → [0,1] | For each number, check whether target minus it was already seen; dictionary maps value to index. |
| 217 | [1,2,1] → True | A set stores unique values only. If length shrinks there is a duplicate. |
| 242 | "eat","tea" → True | Counter compares character frequencies regardless of order. |
| 49 | ["eat","tea","bat"] → groups | Sorting characters gives matching keys for anagrams; append into a dictionary of lists. |
| 238 | [1,2,3,4] → [24,12,8,6] | Store product before each index, then multiply by product after it. No division. |
| 121 | [7,1,5,3,6] → 5 | Maintain cheapest price so far and greatest possible sell profit. |
| 125 | "Aba" → True | Compare left and right valid characters while skipping punctuation and ignoring case. |
| 167 | [2,7,11,15], 9 → [1,2] | Sorted order tells which pointer to move; return 1-based indices. |
| 3 | "abba" → 2 | Window has distinct characters; if repeated, advance left past the prior occurrence. |
| 209 | 7,[2,3,1,2,4,3] → 2 | With positive values, growing increases sum and shrinking reduces it. |
| 20 | "([])" → True | Closing bracket must match the most recently opened bracket. Stack is LIFO. |
| 739 | [30,40,35,50] → [1,2,1,0] | Store unresolved day indices in a decreasing-temperature stack; warmer day resolves them. |
| 704 | [1,3,9],9 → 2 | Middle comparison discards half of sorted search space per iteration. |
| 35 | [1,3,5],4 → 2 | Binary search chooses the first index where value is at least target. |
| 33 | [4,5,6,0,1], 0 → 3 | One half is always sorted; determine whether target lies in it. |
| 206 | 1→2→3 becomes 3→2→1 | Save next node, point current backwards, move forward. |
| 21 | 1→3 and 2→4 become 1→2→3→4 | Smaller head belongs next; use dummy node to avoid first-node special cases. |
| 141 | tail points to head → True | Fast pointer catches slow pointer in a cycle; compare object identity. |
| 104 | root plus one child → 2 | Stack stores each node with depth; track maximum depth. |
| 226 | root with left 2/right 3 → left 3/right 2 | Swap both children at every node using DFS. |
| 102 | 1 with children 2,3 → [[1],[2,3]] | FIFO queue processes nodes by level. |
| 200 | ["110","001"] → 2 | DFS marks each connected land component and counts a new island only once. |
| 70 | 5 → 8 | Last step has length 1 or 2, so ways(n)=ways(n-1)+ways(n-2). |
| 198 | [2,7,9,3,1] → 12 | Choose skip current or take current plus best up to two positions earlier. |
| 53 | [-2,1,-3,4,-1,2,1] → 6 | Decide at each index whether to start a new subarray or extend the old one. |
| 322 | [1,2,5],11 → 3 | Let dp[v] be fewest coins to make v; update from dp[v-coin]+1. |

## Practice plan
- Day 1–2: arrays and hash maps; hand-trace dictionaries.
- Day 3–4: two pointers and windows; trace index movement.
- Day 5–6: stacks and binary search; explain invariants.
- Day 7–8: linked lists; draw pointers before and after each assignment.
- Day 9–10: trees and grids; compare BFS and DFS.
- Day 11–12: DP; write the recurrence and base case before coding.
- Day 13+: solve a new variant without looking at this repository, submit to the judge and record only genuine accepted results.
