class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        visited = set()
        max_a = 0
        directions = [(1,0),(-1,0),(0,1),(0,-1)]
        # dfs
        def dfs(grid, r, c, visited, area):
            # out of bounds, or on water, or already visited
            if r not in range(ROWS) or c not in range(COLS) or (r,c) in visited:
                return 0
            if grid[r][c] == 0:
                return 0
            # found a land piece unvisited
            visited.add((r,c))
            area = 1
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                area += dfs(grid, nr, nc, visited, area)
            return area

        a = 0
        for row in range(ROWS):
            for col in range(COLS):
                a = dfs(grid, row, col, visited, a)
                max_a = max(max_a, a)
                a = 0
        return max_a