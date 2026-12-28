# LC 39: Combination Sum

**Difficulty:** Medium | **Category:** Backtracking | **Pattern:** Take / Skip with reuse | **Solved:** 27 Dec 2026

**Problem:** Find all combinations that add up to `target`. The same number can be used many times. All candidates are different and positive.

**In one line:** The Subsets tree, but take stays on the same `i`, so the number can be used again.

> ## Remember this
>
> - **Take:** `dfs(i, total + x)`, same `i`
> - **Skip:** `dfs(i + 1, total)`, move on
> - **Check success first, then failure**

---

## 1. The tree

`candidates = [2, 3]`, target 4. Each box is `(i, total)`. Left = take, right = skip.

```
                              (0,0)
                        /               \
              (0,2)                           (1,0)
            /       \                       /       \
      (0,4)           (1,2)           (1,3)           (2,0)
      save            /   \           /   \           stop
                  (1,5)   (2,2)   (1,6)   (2,3)
                  big     stop    big     stop
```

Answer: `[[2,2]]`

- **save:** `total == target`
- **big:** `total > target`
- **stop:** no candidates left

---

## 2. Solution

```python
class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        res = []
        cur = []

        def dfs(i, total):
            if total == target:                    # success first
                res.append(cur[:])
                return

            if i == len(candidates) or total > target:
                return                             # out of numbers, or too big

            cur.append(candidates[i])              # choose
            dfs(i, total + candidates[i])          # explore: same i, can reuse
            cur.pop()                              # undo
            dfs(i + 1, total)                      # explore: move on

        dfs(0, 0)
        return res
```

### What I improved

My first version was correct but called `sum(cur)` in every box, which adds up the whole list again each time. Carrying `total` down makes that O(1).

### Why does `cur` need an undo but `total` does not?

- `cur` is one shared list, so a change stays until `pop()`.
- `total + candidates[i]` makes a new number, so this call's own `total` never changes.

### Why check success first?

Here either order works, because the total only changes on a take, and take keeps `i` valid. In Combination Sum II, take moves to `i + 1`, so checking `i == len(candidates)` first would lose answers.

---

## 3. Time and space

**Time = number of boxes × work in each box. Space = height of the tree.**

### First, D = the longest path down

Think of two budgets. Every step spends from one of them:

| Step | What it spends | Most steps |
|---|---|---|
| **Take** | some of the target | target / min(candidates) |
| **Skip** | one candidate | n = `len(candidates)` |

Why min? Taking the smallest number each time gives the most takes.

> **D = target / min(candidates) + n**

For `[2, 3]`, target 4: D = 4/2 + 2 = 4. The longest path in the tree above is 3 steps, so D is an **upper limit**, not the exact depth.

### Time: O(D · 2ᴰ)

**Part 1: how many boxes?** Each box splits into at most 2, so each level at most doubles:

| Level | 0 | 1 | 2 | ... | D |
|---|---|---|---|---|---|
| Most boxes | 1 | 2 | 4 | ... | 2ᴰ |

Added up: 2ᴰ⁺¹ − 1. Drop the constants: **O(2ᴰ) boxes**.

**Part 2: how much work in each box?**

| Box | Work |
|---|---|
| Normal box | compare, `append`, `pop`, one addition: O(1) |
| Box that saves | copies `cur`, at most D numbers: O(D) |

We don't know how many boxes save, so assume the worst: O(D) for every box.

```
Total = 2ᴰ boxes × D work
      = O(D · 2ᴰ)
```

**Check:** the limit for `[2, 3]`, target 4 is 2⁵ − 1 = 31 boxes. The real tree has 11, because branches stop early.

### Space: O(D) extra

| What | Most | Big-O |
|---|---|---|
| Call stack | one path open at a time, D steps | O(D) |
| `cur` | target / min(candidates) numbers | at most O(D) |

**Total:** O(D), not counting the output. The number of answers depends on the input and has no neat formula, but it is at most O(D · 2ᴰ).

### Same formula as Subsets, different depth

| | Choices per box | Depth | Time | Extra space |
|---|---|---|---|---|
| Subsets | 2 | n | O(n · 2ⁿ) | O(n) |
| Combination Sum | 2 | D | O(D · 2ᴰ) | O(D) |

In Subsets, take and skip both move `i`, so the depth is just n. Here take does not move `i`, so it adds target / min(candidates).

### How to say it in an interview

> Each call has two choices, and the depth D is at most target over the smallest candidate, plus n. So the time is O(D · 2ᴰ) as an upper bound, and the extra space is O(D), not counting the output.

---

## 4. How to solve backtracking problems

| Step | Ask | Here |
|---|---|---|
| 1. State | What does each call need to know? | `i`, `total` (and `cur`) |
| 2. Save | When is it an answer? | `total == target`: save a copy, return |
| 3. Stop | When is it hopeless? | `total > target` or no numbers left: return |
| 4. Choices | What can I do here? | take or skip |
| 5. Undo | What did I change that is shared? | `cur.pop()` |

Then trust the recursion, and check it with one tiny tree.

---

**Next:** LC 90 Subsets II (skip duplicates)