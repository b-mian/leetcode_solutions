class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        # check if grid is null or empty
        if not grid or not grid[0]:
            return 0
        
        # using a hashset to track visited nodes
        visited = set()
        area = 0
        # constants to indicate m rows and n columns of grid
        ROWS, COLS = len(grid), len(grid[0])

        def dfs(r, c):
            # check if we are out of bounds or already visited node or on water node
            if (r not in range(ROWS) or c not in range(COLS) or (r,c) in visited or grid[r][c] == 0):
                return 0
            # otherwise, add node as visited
            visited.add((r,c))
            # increment the number of lands found adjacent to one another
            return 1 + dfs(r-1, c) + dfs(r+1, c) + dfs(r, c-1) + dfs(r, c+1)
        
        # iterate over every node in the grid
        for r in range(ROWS):
            for c in range(COLS):
                # get the maximum area of any island formed
                area = max(area, dfs(r, c))
        # TIME COMPLEXITY: O(mn) as we are traversing each element in the grid (m times n)
        # SPACE COMPLEXITY: O(mn) as we are holding at worst all the nodes in the visited set (m times n)
        return area