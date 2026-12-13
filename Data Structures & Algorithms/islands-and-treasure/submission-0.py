class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        q = deque()

        ROWS = len(grid)
        COLS = len(grid[0])

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 0:
                    q.append((r,c))

        visited: set[tuple[int, int]] = set()

        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        dist = 0
        
        while q:
            for _ in range(len(q)):
                r, c = q.popleft()

                if (
                    r < 0 or c < 0
                    or r >= ROWS or c >= COLS
                    or (r, c) in visited
                    or grid[r][c] == -1
                ):
                    continue

                visited.add((r,c))
                grid[r][c] = dist 

                for addR, addC in directions:
                    q.append((r + addR, c + addC))
            dist += 1

        return None 



                



