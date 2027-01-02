class Solution:
    def totalNQueens(self, n: int) -> int:
        cols = set()
        pos_diag = set()                 # "/" diagonals: r + c
        neg_diag = set()                 # "\" diagonals: r - c
        res = 0

        def dfs(r):
            nonlocal res
            if r == n:                   # every row has a queen
                res += 1
                return

            for c in range(n):
                if c in cols or r + c in pos_diag or r - c in neg_diag:
                    continue             # under attack

                cols.add(c)              # choose
                pos_diag.add(r + c)
                neg_diag.add(r - c)

                dfs(r + 1)               # explore: next row

                cols.remove(c)           # undo
                pos_diag.remove(r + c)
                neg_diag.remove(r - c)

        dfs(0)
        return res
