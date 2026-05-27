class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        directions = [(1,0),(-1,0),(0,1),(0,-1)]

        def dfs(r, c, visited):
            # out of bounds, already visited or on water
            if r not in range(ROWS) or c not in range(COLS) or (r,c) in visited:
                return False
            if grid[r][c] == "0":
                return False
            # visit the land
            visited.add((r,c))
            # dfs on the land
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                dfs(nr, nc, visited)
            return True

        islands = 0
        visited = set()
        for row in range(ROWS):
            for col in range(COLS):
                if dfs(row, col, visited):
                    islands += 1
        return islands
                    
        
        

        
