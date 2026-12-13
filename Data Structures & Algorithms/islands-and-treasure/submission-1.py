class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        q = deque();
        m = len(grid);
        n = len(grid[0]);
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 0:
                    q.append([i,j,0]);
        dct = [[0,1],[0,-1],[1,0],[-1,0]];
        visited = [[False] *  n for i in range(m)]
        while q:
            l = len(q);
            for i in range(l):
                oi,oj,d = q.popleft();
                if oi<0 or oi>= m or oj < 0 or oj >=n or grid[oi][oj] ==-1 or visited[oi][oj]:
                    continue;
                grid[oi][oj] = d;
                visited[oi][oj] = True;
                for di,dj in dct:
                    ni = di+oi;
                    nj = dj+oj;
                    q.append([ni,nj,d+1]);
        return;