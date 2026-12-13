class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        maxArea = 0

        ROWS = len(grid)
        COLS = len(grid[0])

        #                 ( r ,  c )
        visited: set[tuple[int, int]] = set()

        def bfs(initialR, initialC):
            q = deque()
            q.append((initialR, initialC))

            area = 0
            
            while q:
                r, c = q.popleft()
                
                if (r, c) in visited:
                    continue
                
                visited.add((r, c))

                if (
                    r < 0 or c < 0
                    or r >= ROWS or c >= COLS
                    or grid[r][c] == 0
                ):
                    continue             

                area += 1
                grid[r][c] = 0

                q.append((r + 1, c))
                q.append((r - 1, c))
                q.append((r, c + 1))
                q.append((r, c - 1))

            return area
         
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1:
                    area = bfs(r, c)
                    maxArea = max(area, maxArea)

        return maxArea