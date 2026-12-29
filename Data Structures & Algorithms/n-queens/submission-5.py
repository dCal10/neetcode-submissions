class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        used = [[0] * n for _ in range(n)]
        pos, sol = [], []
        def updateRowButOg(row: int, delta: int, cellCol: int) -> None:
            for col, _ in enumerate(used[row]):
                if col == cellCol:
                    continue
                used[row][col] += delta
        def updateColButOg(col: int, delta: int, cellRow: int) -> None:
            for index, row in enumerate(used):
                if index == cellRow:
                    continue
                row[col] += delta
        def updateDiagButOg(delta: int, cellRow: int, cellCol: int) -> None:
            directions = [[-1, -1], [-1, 1], [1, 1], [1, -1]]
            for dr, dc in directions:
                row, col = cellRow + dr, cellCol + dc
                while 0 <= row < n and 0 <= col < n:
                    used[row][col] += delta
                    row += dr
                    col += dc
        def backtrack(row: int):
            if row == n:
                pos.append(sol[:])
                return
            for col, rowArray in enumerate(used):
                if used[row][col] != 0:
                    continue

                sol.append((row, col))
                updateRowButOg(row, 1, col)
                updateColButOg(col, 1, row)
                updateDiagButOg(1, row, col)
                used[row][col] += 1
                backtrack(row + 1)

                sol.pop()
                used[row][col] -= 1
                updateRowButOg(row, -1, col)
                updateColButOg(col, -1, row)
                updateDiagButOg(-1, row, col)
        backtrack(0)
        
        ans = []
        for sol in pos:
            board = [["."] * n for _ in range(n)]
            for row, col in sol:
                board[row][col] = "Q"
                
            ans.append(["".join(row) for row in board])
        return ans


            
