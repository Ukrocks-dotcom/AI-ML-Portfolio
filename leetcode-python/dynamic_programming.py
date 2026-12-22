"""Dynamic programming: reuse solved subproblems."""
def climb_stairs(n: int) -> int:
    """LC 70 — ways[i] = ways[i-1] + ways[i-2]; O(n) time, O(1) space."""
    a, b = 1, 1
    for _ in range(n):
        a, b = b, a+b
    return a


def house_robber(nums: list[int]) -> int:
    """LC 198 — take current plus non-adjacent best, or skip; O(n), O(1)."""
    prev2 = prev1 = 0
    for cash in nums:
        current = max(prev1, prev2+cash)
        prev2, prev1 = prev1, current
    return prev1


def max_subarray(nums: list[int]) -> int:
    """LC 53 — Kadane algorithm; non-empty input; O(n) time, O(1) space."""
    best = current = nums[0]
    for i in range(1, len(nums)):
        n = nums[i]
        current = max(n, current+n)  # Start fresh or extend previous subarray.
        best = max(best, current)
    return best


def coin_change(coins: list[int], amount: int) -> int:
    """LC 322 — minimum coins using bottom-up DP; O(amount*len(coins)) time."""
    dp = [amount+1] * (amount+1)
    dp[0] = 0
    for value in range(1, amount+1):
        for coin in coins:
            if coin <= value:
                dp[value] = min(dp[value], dp[value-coin]+1)
    return -1 if dp[amount] > amount else dp[amount]
