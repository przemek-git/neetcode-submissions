class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        maxArea = 0

        ROWS = len(grid)
        COLS = len(grid[0])

        #                 ( r ,  c )
        visited: set[tuple[int, int]] = set()

        def dfs(r, c):
            if (r, c) in visited:
                return 0

            visited.add((r, c))

            if (
                r < 0 or c < 0
                or r >= ROWS or c >= COLS
                or grid[r][c] == 0
            ):
                return 0            

            area = 1

            area += dfs(r, c - 1)
            area += dfs(r, c + 1)
            area += dfs(r - 1, c)
            area += dfs(r + 1, c)

            return area
        

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1:
                    area = dfs(r, c)
                    maxArea = max(area, maxArea)

        return maxArea