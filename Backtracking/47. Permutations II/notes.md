# LC 47: Permutations II

**Difficulty:** Medium | **Category:** Backtracking | **Pattern:** Loop + used + seen | **Solved:** 31 Dec 2026 (learned the fix, then wrote it myself)

**Problem:** Return all the unique orderings of `nums`. `nums` can contain duplicates.

**In one line:** Permutations, but in each slot every value is tried only once.

> ## Remember this
>
> **One dfs fills one slot. `used` = already in `cur`. `seen` = already tried in this slot.**
>
> One slot, one try per number.

---

## 1. Solution

```python
class Solution:
    def permuteUnique(self, nums: list[int]) -> list[list[int]]:
        cur, res, used = [], [], [False] * len(nums)

        def dfs():
            if len(cur) == len(nums):        # every slot filled
                res.append(cur[:])
                return

            seen = set()                     # values already tried in THIS slot

            for i in range(len(nums)):
                if used[i]:                  # already in cur
                    continue
                if nums[i] in seen:          # this slot already tried this value
                    continue

                seen.add(nums[i])
                cur.append(nums[i])          # choose
                used[i] = True

                dfs()                        # explore: fill the next slot

                cur.pop()                    # undo
                used[i] = False

        dfs()
        return res
```

`seen` needs no undo: it is created inside `dfs`, so every slot gets a fresh one and it disappears when the call ends.

---

## 2. Side by side with Permutations

```
PERMUTATIONS                       PERMUTATIONS II
──────────────────────────────     ──────────────────────────────
def dfs():                         def dfs():
  if len(cur) == len(nums):          if len(cur) == len(nums):
    res.append(cur[:])                 res.append(cur[:])
    return                             return

                                     seen = set()               ← new

  for i in range(len(nums)):         for i in range(len(nums)):
    if used[i]:                        if used[i]:
      continue                           continue
                                       if nums[i] in seen:      ← new
                                         continue

                                       seen.add(nums[i])        ← new
    cur.append(nums[i])                cur.append(nums[i])
    used[i] = True                     used[i] = True
    dfs()                              dfs()
    cur.pop()                          cur.pop()
    used[i] = False                    used[i] = False
```

---

## 3. Where the duplicate comes from

Name the two 1s **1a** and **1b**. Without the fix, `[1a, 1b, 2]` gives 6 answers, 3 of them repeats:

```
[]
├── 1a
│   ├── 1b → 2       [1,1,2]
│   └── 2  → 1b      [1,2,1]
├── 1b
│   ├── 1a → 2       [1,1,2]   repeat
│   └── 2  → 1a      [1,2,1]   repeat
└── 2
    ├── 1a → 1b      [2,1,1]
    └── 1b → 1a      [2,1,1]   repeat
```

The whole 1b branch copies the 1a branch. After 1a's branch finishes, it is popped and **unmarked**, so when 1b goes into slot 0, 1a is free and goes into slot 1. Same result, different indexes.

**The fix:** 1 can go in the first slot, just once. 1a already did the "1 in slot 0" job, so 1b is skipped there.

---

## 4. The tree with the fix

```
                          [ _ _ _ ]                         fill slot 1
                    /         |         \
                  1a       1b SKIP       2
                  /                       \
             [ 1 _ _ ]                 [ 2 _ _ ]            fill slot 2
             /       \                 /       \
           1b         2              1a      1b SKIP
           /           \             /
     [ 1 1 _ ]     [ 1 2 _ ]     [ 2 1 _ ]                  fill slot 3
         |             |             |
         2             1b            1b
         |             |             |
     [ 1 1 2 ]     [ 1 2 1 ]     [ 2 1 1 ]                  full → save
```

3 answers, no repeats.

| Call | i=0 (1a) | i=1 (1b) | i=2 (2) |
|---|---|---|---|
| `[]` slot 1 | use, seen = {1} | 1 in seen → SKIP | use |
| `[1a]` slot 2 | used | use, seen = {1} | use |
| `[1a,1b]` slot 3 | used | used | use → [1,1,2] |
| `[1a,2]` slot 3 | used | use → [1,2,1] | used |
| `[2]` slot 2 | use, seen = {1} | 1 in seen → SKIP | used |
| `[2,1a]` slot 3 | used | use → [2,1,1] | used |

Same 1b, two results: skipped in slot 1, allowed in slot 2, because slot 2 is a new call with an empty `seen`.

**Check any box:** every arrow going down from it must be a different number.

---

## 5. Other ways (know they exist)

| Way | Idea | Note |
|---|---|---|
| `set` at the end | build all, remove repeats | right answer, but builds n! lists even when there is 1 answer |
| Sort + `not used[i - 1]` | `if i > 0 and nums[i] == nums[i-1] and not used[i-1]: continue` | same job as `seen`, no set. "Always use 1a before 1b." Learn on the second round |

```python
nums.sort()
...
if i > 0 and nums[i] == nums[i - 1] and not used[i - 1]:
    continue        # 1a is free → it was just tried in this slot → skip 1b
```

---

## 6. Time and space

Worst case is all different numbers, which is plain Permutations.

- **Time: O(n! · n)**, about n! boxes, each does n work
- **Extra space:** n + 1 open calls, `cur` and `used` are O(n). But every open call also keeps its own `seen`: sizes up to n, n−1, ..., 1 on one path, so **O(n²)** with the `seen` version
- **Output: O(n! · n)**

The `not used[i - 1]` version has no sets, so its extra space stays **O(n)**. In practice n ≤ 8 here, so both are fine.

---

## 7. Interview explanation

> Each dfs call fills one slot. I go through every number, and if it isn't used, I pick it, mark it, and recurse. When that returns, I undo and try the next number in the same slot. The base case is all slots filled: save a copy. With duplicates, two equal numbers in the same slot give the same result, so each call keeps a set of values it already tried in that slot and skips repeats.

---

**Revise:** Fri → in a week → in a month. When you come back, don't re-trace the tree, just reread the box at the top.
