class Solution:
    def partition(self, s: str) -> list[list[str]]:
        res, cur = [], []

        def is_pal(piece):
            return piece == piece[::-1]

        def dfs(i):                          # i = first letter of the next piece
            if i == len(s):                  # nothing left to cut
                res.append(cur[:])
                return

            for j in range(i, len(s)):       # j = last letter of the piece
                piece = s[i:j+1]
                if is_pal(piece):            # rule
                    cur.append(piece)        # choose
                    dfs(j+1)                 # explore: cut what's left
                    cur.pop()                # undo

        dfs(0)
        return res