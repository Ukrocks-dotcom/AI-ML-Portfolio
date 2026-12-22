# Original Python practice solution; LeetCode provides node types where needed.
from collections import Counter, defaultdict, deque

class Solution:
    def numIslands(self, grid: list[list[str]]) -> int:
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
