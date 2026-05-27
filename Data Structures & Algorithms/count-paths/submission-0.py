class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        # empty grid
        if n == 0: return 0

        def memo(r, c, cache):
            # out of bounds
            if r == m or c == n:
                return 0
            # already completed subproblem
            if cache[r][c] > 0:
                return cache[r][c]
            # at the bottom-right corner
            if r == m-1 and c == n-1:
                return 1

            cache[r][c] = memo(r+1, c, cache) + memo(r, c+1, cache)
            return cache[r][c]

        return memo(0, 0, [[0] * n for i in range(m)])

            