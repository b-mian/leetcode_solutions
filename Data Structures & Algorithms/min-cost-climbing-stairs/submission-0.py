class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        
        def climb(i, cost, cache):
            # at the top of the staircase
            if i >= len(cost):
                return 0
            # already computed subproblem
            if i in cache:
                return cache[i]
            # add current cost to cache
            cache[i] = cost[i]
            if i < len(cost):
                cache[i] += min(climb(i+1, cost, cache), climb(i+2, cost, cache))

            return cache[i]



        return min(climb(0, cost, {}), climb(1, cost, {}))