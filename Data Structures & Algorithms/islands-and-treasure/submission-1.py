class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        ROWS, COLS = len(grid), len(grid[0])
        INF = 2147483647 
        q = deque()
        directions = [(-1, 0), (1, 0), (0, 1), (0 , -1)]
        #go through aand add (r.c) in q where grid at that point is 0
        for rowI, row in enumerate(grid):
            for colI, val in enumerate(row):
                if val == 0:
                    q.append((rowI, colI))


        #print(q)
        #def bdfs
        def bfs() -> None:
            #while q:
            while q:

            #num = pop, if valid i.e (r,c) in bounds and = inf, then change curr value to num + 1 and add to q
                #print(q)
                row, col = q.popleft()
                num = grid[row][col]
                for dr, dc in directions:
                    newR, newC = dr + row, dc + col
                    if newR >= ROWS or newR < 0 or newC >= COLS or newC < 0 or grid[newR][newC] != INF:
                        continue
                    grid[newR][newC] = num + 1
                    q.append((newR, newC))
                    


        
        # call bfs
        bfs()
        