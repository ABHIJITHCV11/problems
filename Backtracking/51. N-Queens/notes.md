# LC 51: N-Queens

**Difficulty:** Hard | **Category:** Backtracking | **Pattern:** One slot at a time + rule | **Learned:** 2 Jan 2027 (from the code)

**Problem:** Put `n` queens on an `n × n` board so that no two attack each other. Return every such board.

**In one line:** One queen per row. In each row, try every column that no earlier queen can hit.

> ## Remember this
>
> - **Can't place at `(r, c)` if the column, the `/` diagonal or the `\` diagonal is taken**
> - `/` has the same **`r + c`**, `\` has the same **`r - c`**
> - **Four things done, four things undone**

---

## 1. Solution

```python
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
```

The top and bottom halves mirror each other:

```
add c,     add r+c,     add r-c,     put Q
                dfs(r + 1)
remove c,  remove r+c,  remove r-c,  put .
```

Forget one undo and those squares stay blocked forever.

---

## 2. The diagonal trick (the only new idea)

```
 r + c                     r - c

  0   1   2   3             0  -1  -2  -3
  1   2   3   4             1   0  -1  -2
  2   3   4   5             2   1   0  -1
  3   4   5   6             3   2   1   0

 same number along "/"     same number along "\"
```

- Going down a `\`, `r` and `c` both grow by 1, so `r - c` stays the same.
- Going down a `/`, `r` grows by 1 and `c` shrinks by 1, so `r + c` stays the same.

Two queens share a diagonal when these numbers match. No need to walk along the board.

**Example:** queen at row 0, column 1

```
row 0    .  Q  .  .
row 1    x  x  x  ✓      0 and 2 are diagonals, 1 is the column
```

---

## 3. Trace: `n = 4`, up to the first answer

```
dfs(0)  c=0 → place
│ dfs(1)  c=0 ✗  c=1 ✗  c=2 → place
│ │ dfs(2)  c=0 ✗  c=1 ✗  c=2 ✗  c=3 ✗     no safe column
│ │ ↩ return
│ │ remove (1,2)
│ │ c=3 → place
│ │ │ dfs(2)  c=0 ✗  c=1 → place
│ │ │ │ dfs(3)  all ✗
│ │ │ │ ↩ return
│ │ │ remove (2,1),  c=2 ✗  c=3 ✗
│ │ │ ↩ return
│ │ remove (1,3)
│ ↩ return
│ remove (0,0)
│
dfs(0)  c=1 → place          . Q . .
  dfs(1)  c=3 → place        . . . Q
    dfs(2)  c=0 → place      Q . . .
      dfs(3)  c=2 → place    . . Q .
        dfs(4)  r == n → SAVE
```

The only other answer for `n = 4` is its mirror image: columns 2, 0, 3, 1.

---

## 4. What I asked

**What stops the code from going on when a row has no safe column?**

`dfs(r + 1)` is the **only door** to the next row, and `continue` jumps back up before reaching it. All columns attacked → no `dfs` call → loop ends → return to the row above, which removes its queen and tries its next column. A dead end needs no special code, it just runs out of choices.

**Is `board[r]` a string?**

No, it is a list, so `board[r][c] = "Q"` works. Strings can't be changed (`TypeError`). I turn each row into a string only when saving: `"".join([".", "Q", ".", "."])` → `".Q.."`

**Why no `[:]` when saving?**

`join` makes new strings, so later changes to the board can't touch them.

---

## 5. It's Permutations with more rules

| Permutations | N-Queens |
|---|---|
| slot | row |
| which number? | which column? |
| `used` | `cols`, `pos_diag`, `neg_diag` |
| all slots filled → save | `r == n` → save |

There is no row set, because each `dfs` call places only one queen in its row.

---

## 6. Time and space

- **Time: about O(n!)** as an upper limit for the search: n choices in the first row, then fewer in each row. Saving costs another n² per answer.
- **Extra space: O(n²)** for the board. The sets and the call stack are O(n).
- **Output:** n² per answer.

### How to say it in an interview

> I place one queen per row, so rows never clash. For each column I check three sets: columns, r + c for one diagonal and r − c for the other. If it's safe I place the queen, recurse to the next row, then undo. When every row is filled I save the board. About n factorial time, and n squared extra space for the board.

---

**To do:** write it from memory. First say the rule: when can I not put a queen at `(r, c)`?
