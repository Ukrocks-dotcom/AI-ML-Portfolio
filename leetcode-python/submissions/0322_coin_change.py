# Original Python practice solution; LeetCode provides node types where needed.
from collections import Counter, defaultdict, deque

class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        """LC 322 — minimum coins using bottom-up DP; O(amount*len(coins)) time."""
        dp = [amount+1] * (amount+1)
        dp[0] = 0
        for value in range(1, amount+1):
            for coin in coins:
                if coin <= value:
                    dp[value] = min(dp[value], dp[value-coin]+1)
        return -1 if dp[amount] > amount else dp[amount]
