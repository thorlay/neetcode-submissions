from collections import deque

class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        m, n = len(grid), len(grid[0])
        q = deque()
        INF = 2147483647
        dct = [(0,1), (0,-1), (1,0), (-1,0)]

        for i in range(m):
            for j in range(n):
                if grid[i][j] == 0:
                    q.append((i, j))

        while q:
            x, y = q.popleft()

            for di, dj in dct:
                nx, ny = x + di, y + dj

                if not (0 <= nx < m and 0 <= ny < n):
                    continue

                if grid[nx][ny] != INF:
                    continue

                grid[nx][ny] = grid[x][y] + 1
                q.append((nx, ny))