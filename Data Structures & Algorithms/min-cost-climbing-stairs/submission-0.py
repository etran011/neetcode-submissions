from typing import List


class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        # Mutate cost in-place from right to left so cost[i] holds
        # the minimum cost to reach the top starting at index i.
        for i in range(len(cost) - 3, -1, -1):
            cost[i] += min(cost[i + 1], cost[i + 2])

        return min(cost[0], cost[1])
        