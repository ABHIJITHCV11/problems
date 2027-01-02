# LC 52: N-Queens II

**Difficulty:** Hard | **Category:** Backtracking | **Pattern:** One slot at a time + rule, counting | **Solved:** 2 Jan 2027

**Problem:** Return how many ways there are to put `n` queens on an `n × n` board so that no two attack each other.

**In one line:** [N-Queens](../51.%20N-Queens/notes.md) without the board. Count instead of saving.

> ## Remember this
>
> **`res += 1` inside `dfs` needs `nonlocal res`.** `res.append(x)` doesn't.

---

## 1. Solution

```python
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
```

---

## 2. What changed from N-Queens

| | N-Queens | N-Queens II |
|---|---|---|
| Result | `res = []` | `res = 0` |
| Base case | save the board | `res += 1` |
| Board | needed | gone |
| Undo | four things | three things |

---

## 3. Why `nonlocal`?

`res += 1` means `res = res + 1`. When Python sees `res =` inside a function, it assumes a **new local variable**, then crashes because it has no value yet (`UnboundLocalError`).

| Line | Changes | Needs `nonlocal`? |
|---|---|---|
| `res += 1` | the name | yes |
| `res.append(x)` | the list | no |
| `res[0] += 1` | the list | no |
| `self.count += 1` | the object | no |

---

## 4. Four ways to count

**1. `nonlocal`**: what I used. Clear and fine in interviews.

**2. A list**

```python
count = [0]
def dfs(r):
    count[0] += 1
```

**3. `self.count`**: the one I used in Trees. It is an instance variable, so it belongs to the object.

```python
def totalNQueens(self, n: int) -> int:
    self.count = 0        # set it INSIDE the method: fresh start for every call
```

At class level, a second call on the same object would continue from the old count.

**4. Return the count**: no outside variable. The cleanest, and the style I'll need for DP.

```python
def dfs(r):
    if r == n:
        return 1                  # found one way

    total = 0
    for c in range(n):
        if c in cols or r + c in pos_diag or r - c in neg_diag:
            continue
        # place the queen
        total += dfs(r + 1)       # add what the lower rows found
        # remove the queen
    return total

return dfs(0)
```

Same idea as `return take + skip`, just with a loop.

---

## 5. Time and space

- **Time: about O(n!)** as an upper limit, same search as N-Queens
- **Extra space: O(n)** for the three sets and the call stack. No board, so no n².

---

**Revise:** redo N-Queens from memory, then turn it into this one. Try way 4 on the second round.
