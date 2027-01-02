class Solution:
    def solveNQueens(self, n: int) -> list[list[str]]:
        cols = set()
        pos_diag = set()                 # "/" diagonals: r + c
        neg_diag = set()                 # "\" diagonals: r - c

        res = []
        board = [["."] * n for _ in range(n)]

        def dfs(r):
            if r == n:                   # every row has a queen
                res.append(["".join(row) for row in board])
                return

            for c in range(n):
                if c in cols or r + c in pos_diag or r - c in neg_diag:
                    continue             # under attack

                cols.add(c)              # choose
                pos_diag.add(r + c)
                neg_diag.add(r - c)
                board[r][c] = "Q"

                dfs(r + 1)               # explore: next row

                cols.remove(c)           # undo
                pos_diag.remove(r + c)
                neg_diag.remove(r - c)
                board[r][c] = "."

        dfs(0)
        return res
