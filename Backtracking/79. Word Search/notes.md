# LC 79: Word Search

**Difficulty:** Medium | **Category:** Backtracking | **Pattern:** DFS on a grid, mark / unmark | **Started:** 1 Jan 2027 (learned from the code, write it from memory still to do)

**Problem:** Return True if `word` can be spelled by walking from cell to neighbouring cell (up, down, left, right), without using a cell twice.

```
A B C E
S F C S        word = "SEE"   →   True
A D E E
```

**In one line:** Stand on every cell and ask "can I spell the word starting here?"

> ## Remember this
>
> **Mark, explore 4 ways, unmark.** Write `#`, try down/up/right/left for the next letter, put the letter back.

---

## 1. Solution

```python
class Solution:
    def exist(self, board: list[list[str]], word: str) -> bool:
        rows, cols = len(board), len(board[0])

        def dfs(r, c, i):                    # can word[i:] be spelled from (r, c)?
            if i == len(word):               # every letter matched
                return True

            if r < 0 or r >= rows or c < 0 or c >= cols:   # off the grid
                return False
            if board[r][c] != word[i]:       # wrong letter, or already used ("#")
                return False

            board[r][c] = "#"                # mark as used

            found = (dfs(r + 1, c, i + 1) or     # down
                     dfs(r - 1, c, i + 1) or     # up
                     dfs(r, c + 1, i + 1) or     # right
                     dfs(r, c - 1, i + 1))       # left

            board[r][c] = word[i]            # undo: put the letter back
            return found

        for r in range(rows):                # try every starting cell
            for c in range(cols):
                if dfs(r, c, 0):
                    return True
        return False
```

---

## 2. My recipe applied

| Step | Here |
|---|---|
| Base case | `i == len(word)`: all letters found |
| Choices | down, up, right, left |
| Rules | not off the grid, right letter, not already used |
| Mark, explore, unmark | write `#`, try 4 ways, put the letter back |

The `#` covers two rules at once: it never equals a letter, so a used cell just looks like a wrong letter.

**Why put the letter back?** Another path (from another start) might need that cell. Same reason as `used[i] = False` in Permutations.

---

## 3. Example: "SEE"

```
A B C E
S F C S        start at the S on the right
A D E E
```

1. **S** matches. Go down → E
2. **E** matches. Right is off the grid, up is `#`, go left → E
3. **E** matches. `i` is now 3 → True

The S on the left was tried first, but none of its neighbours is an E, so it gave up right away.

---

## 4. What's different from the earlier problems

- **Returns True/False.** Only one path is needed, not all of them. `or` stops as soon as one direction works.
- **Many starting points.** The two loops at the bottom start a dfs from every cell.
- **Closest to tree DFS**, but with 4 directions. Leads straight into Graphs (Number of Islands).

---

## 5. Time and space

L = `len(word)`.

- **Time: O(rows · cols · 4ᴸ)**: every cell can be a start, and each letter tries at most 4 directions
- **Extra space: O(L)**: one open call per letter

---

**To do:** write it from memory, then explain it in 4 sentences (one call → when I return True → choices → undo).
