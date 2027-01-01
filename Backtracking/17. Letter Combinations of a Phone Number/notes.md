# LC 17: Letter Combinations of a Phone Number

**Difficulty:** Medium | **Category:** Backtracking | **Pattern:** Loop, one slot per digit | **Solved:** 31 Dec 2026 (learned from the code, rewrite from memory still to do)

**Problem:** Given a string of digits 2–9, return every letter string the phone keypad could type.

**In one line:** Slot i is filled by the letters of digit i.

> ## Remember this
>
> **`dfs(i)` = fill slot i using digit i's letters.** Choose, go to the next digit, undo.

---

## 1. Why recursion and not loops?

```
digits "23", by hand:          with recursion:

for a in "abc":                dfs(0): loop over "abc"
    for b in "def":              dfs(1): loop over "def"
        save a + b                 dfs(2): save
```

2 digits need 2 nested loops, 3 digits need 3. You don't know how many digits you'll get, so you can't write the loops by hand. **Each dfs call is one loop**, and recursion nests them for you.

---

## 2. Solution

```python
class Solution:
    def letterCombinations(self, digits: str) -> list[str]:
        if not digits:                       # "" → no combinations
            return []

        letters = {
            "2": "abc", "3": "def",  "4": "ghi", "5": "jkl",
            "6": "mno", "7": "pqrs", "8": "tuv", "9": "wxyz",
        }
        res, cur = [], []

        def dfs(i):                          # i = which slot / digit we're filling
            if i == len(digits):
                res.append("".join(cur))     # list of letters → string
                return

            for ch in letters[digits[i]]:    # only this digit's letters
                cur.append(ch)               # choose
                dfs(i + 1)                   # explore: next digit
                cur.pop()                    # undo

        dfs(0)
        return res
```

### `i` is slot and digit at the same time

Slot 0 is always filled by digit 0, slot 1 by digit 1, so it's one number, not two jobs.

| i | digits[i] | letters[digits[i]] | Loop over |
|---|---|---|---|
| 0 | "2" | "abc" | a, b, c |
| 1 | "3" | "def" | d, e, f |
| 2 | – | – | all full → save |

`i` is always equal to `len(cur)`, so `dfs()` with `letters[digits[len(cur)]]` also works. Keep `i`, it reads better.

7 (`pqrs`) and 9 (`wxyz`) have 4 letters. The `for` loop handles that by itself.

---

## 3. Fixes from my first attempt

| Mine | Change | Why |
|---|---|---|
| base case `len(cur) == len(digits)` | kept (or `i == len(digits)`) | was right |
| `l1 = 'abc'`, `l2 = 'def'` | one dictionary | works for any digit |
| `range(l1)` | `for ch in ...` | `range` needs a number, not a string |
| `cur.append(l1)` | `cur.append(ch)` | add one letter, not all of "abc" |
| `used` | removed | each slot has its own letters, nothing can be reused |
| `res.append(cur[:])` | `"".join(cur)` | answer is a string |
| no empty check | `if not digits: return []` | `""` should give `[]`, not `[""]` |

---

## 4. The tree for "23"

```
                  []
        /         |         \
       a          b          c          digit 2
     / | \      / | \      / | \
    d  e  f    d  e  f    d  e  f       digit 3
```

3 × 3 = 9 answers: ad, ae, af, bd, be, bf, cd, ce, cf.

---

## 5. The loop template

```python
def dfs(...):
    if full:
        save
        return

    for choice in choices_for_this_slot:
        choose
        dfs(...)
        undo
```

| Problem | Choices for this slot |
|---|---|
| Permutations | every unused number |
| Permutations II | every unused number, not already tried here |
| Letter Combinations | the letters of digit i |

For any new problem: **what is a slot, and what can go in it?**

---

## 6. Time and space

n = `len(digits)`. Each slot has at most 4 choices.

- **Time: O(n · 4ⁿ)**: at most 4ⁿ answers, each takes n to join
- **Extra space: O(n)**: n + 1 open calls and `cur`
- **Output: O(n · 4ⁿ)**

---

**To do:** write it from memory.
