class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        #iterate through and get count of fruits, storing rotten fruits in q with time t = 0 and adding len_processed
        ROWS, COLS = len(grid), len(grid[0])
        directions = [(-1, 0),(1, 0), (0, 1), (0, -1) ]
        total, processed = 0, 0
        finaltime = 0
        q = deque()
        
        for r, row in enumerate(grid):
            for c, val in enumerate(row):
                if val == 0:
                    continue
                if val == 2:
                    q.append(((r, c), 0))
                    processed += 1
                total += 1
                

        while q:
            # pop node (row, col), time
            (row, col), time = q.popleft()
            # go through each direction of node
            for dr, dc in directions:
                newr, newc = row + dr, col + dc                
                #if valid index and is fresh (1) add to q with t + 1, add len processed
                if newr < 0 or newc < 0 or newr >= ROWS or newc >= COLS or grid[newr][newc] != 1:
                    continue
                q.append(((newr, newc), time + 1))
                processed += 1
                finaltime = max(finaltime, time + 1)
                #change in grid to 2
                grid[newr][newc] = 2
        # if len of nodes != len processed return -1
        if total != processed:
            return -1
        return finaltime