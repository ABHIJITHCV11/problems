# LC 131: Palindrome Partitioning

**Difficulty:** Medium | **Category:** Backtracking | **Pattern:** Loop + rule | **Learned:** 1 Jan 2027 (from the code)

**Problem:** Show every way to cut the string so that each piece is a palindrome.

**In one line:** Try every first piece. If it is a palindrome, cut what is left the same way.

> ## Remember this
>
> - **Rule first, then append, explore, pop inside it**
> - `i` = first letter of the piece, `j` = last letter of the piece
> - Next piece starts at `j + 1`

---

## 1. Understanding the question

**Partition = cut the string into pieces.** Every letter ends up in some piece. Nothing is skipped and nothing is moved.

All the ways to cut `"aab"`:

| Cut | Every piece a palindrome? | Keep? |
|---|---|---|
| a, a, b | yes | yes |
| a, ab | ab is not | no |
| aa, b | yes | yes |
| aab | aab is not | no |

Answer: `[[a, a, b], [aa, b]]`

---

## 2. Solution

```python
class Solution:
    def partition(self, s: str) -> list[list[str]]:
        res, cur = [], []

        def is_pal(piece):
            return piece == piece[::-1]      # same forwards and backwards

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
```

- **`i` stays still** in the loop, and **`j` moves right**, so the piece gets longer.
- **`dfs(j+1)`, not `dfs(i+1)`**: the whole piece is used up.

---

## 3. Trace: `"aba"`

```
dfs(0)   left to cut: "aba"
│ j=0: "a" ✓    cur = [a]
│
│   dfs(1)   left: "ba"
│   │ j=1: "b" ✓    cur = [a, b]
│   │
│   │   dfs(2)   left: "a"
│   │   │ j=2: "a" ✓    cur = [a, b, a]
│   │   │
│   │   │   dfs(3)   nothing left → SAVE [a, b, a]
│   │   │   ↩ return
│   │   │
│   │   │ pop → [a, b]
│   │   │ loop finished
│   │   ↩ return
│   │
│   │ pop → [a]
│   │ j=2: "ba" ✗   skip
│   │ loop finished
│   ↩ return
│
│ pop → []
│ j=1: "ab" ✗   skip
│ j=2: "aba" ✓    cur = [aba]
│
│   dfs(3)   nothing left → SAVE [aba]
│   ↩ return
│
│ pop → []
│ loop finished
↩ done
```

Every call says: **"here's what's left, let me try every first piece."**

In a drawing: **box** = one `dfs` call, **label** = `cur`, **arrow** = the piece you chose.

---

## 4. Mistake to avoid

Starting the loop at `i + 1` while using `s[i:j+1]` skips the single letters, so `"aab"` gives `[]`.

Pick one style and don't mix them:

| `j` means | Loop | Piece | Next call |
|---|---|---|---|
| **the last letter** (mine) | `range(i, len(s))` | `s[i:j+1]` | `dfs(j+1)` |
| one past the end | `range(i+1, len(s)+1)` | `s[i:j]` | `dfs(j)` |

**Check:** what is the smallest piece my loop tries? It should be one letter.

---

## 5. Time and space

**Time: O(n · 2ⁿ).** At each gap between letters you cut or don't cut:

```
a ? a ? b        2 gaps, 2 choices each  →  4 ways
```

- n − 1 gaps give 2ⁿ⁻¹ ways, so O(2ⁿ)
- Copying each answer costs up to n
- Worst case is `"aaaa"`, where every piece is a palindrome

**Extra space: O(n)** for the call stack (at most n + 1 calls) and `cur` (at most n pieces).

**Output:** up to O(n · 2ⁿ).

### How to say it in an interview

> Each gap is either cut or not, so about 2 to the n ways, and up to n to copy each. O(n · 2ⁿ) time and O(n) extra space.

---

## 6. Substring, subsequence, subset

Each piece here is a **substring**.

| | Can I skip inside? | Does order matter? | From "abc" |
|---|---|---|---|
| Substring / subarray | no | yes | ab, bc, but not ac |
| Subsequence | yes | yes | ac, but not ca |
| Subset | yes | no | {a,c} is the same as {c,a} |

---

**To do:** write it from memory