# LC 40: Combination Sum II

**Difficulty:** Medium | **Category:** Backtracking | **Pattern:** Take / Skip + skip duplicates | **Solved:** 28 Dec 2026 (with hints)

**Problem:** Find all unique combinations that add up to `target`. Each number in `candidates` can be used once. `candidates` can contain duplicates.

**In one line:** Sort, then on the skip side, jump past all the equal numbers.

> ## Remember this
>
> - **Sort first**, so equal numbers sit together
> - **Take:** `dfs(i + 1, total + x)`, one step, so the next equal number is still available
> - **Skip:** jump past **all** the equal numbers, then `dfs(i + 1, total)`
>
> The same trick solves Subsets II.

---

## 1. Understanding the question

Think of coins. `candidates = [1, 1, 2]` means two ₹1 coins and one ₹2 coin. Pay exactly `target`.

| Rule | Meaning |
|---|---|
| **1. What I can use** | Each coin once. Two 1s are there, so using both is fine, but not three. |
| **2. What I can list** | The same combination only once. |

| Target | Answer |
|---|---|
| 2 | [1,1] and [2] |
| 3 | [1,2] only once, not `[[1,2], [1,2]]` |
| 4 | [1,1,2] |

---

## 2. Where the duplicate comes from

Name the two 1s **1a** and **1b**. For target 3, plain take/skip finds `[1,2]` twice:

| Path | 1a | 1b | 2 | `cur` | |
|---|---|---|---|---|---|
| A | take | skip | take | [1,2] | keep |
| B | **skip** | **take** | take | [1,2] | repeat, block it |

**The rule: once you skip a 1, skip all the remaining 1s too.**

### What if both 1s are needed?

Still allowed: take 1a, then take 1b. They go in different slots, and nothing was skipped before taking.

| | Slot 1 | Slot 2 | Slot 3 |
|---|---|---|---|
| Allowed | 1a | 1b | 2 |
| Allowed | 1a | 2 | |
| Blocked | **1b** | 2 | |

### Why nothing is lost

After taking 1a, everything after it is still available, including 1b. So 1a already covers every combination that could start with 1b.

```
1a first:   [1]   [1,1]   [1,2]   [1,1,2]
1b first:   [1]           [1,2]
```

**At each slot, try each different number only once.**

### Why sort?

1. Equal numbers sit together, so they are easy to jump past.
2. It stops the same combination in a different order. Without sorting, `[1,2,1]` with target 3 gives both [1,2] and [2,1].

---

## 3. The tree

`candidates = [1, 1, 2]`, target 3. Each box is `(i, total)`. Left = take, right = skip.

```
                              (0,0)
                        /               \
              (1,1)                           (2,0)   <- jumped past 1b
            /       \                       /       \
      (2,2)           (2,1)           (3,2)           (3,0)
      /   \           /   \           stop            stop
  (3,4)   (3,2)   (3,3)   (3,1)
  big     stop    save    stop
```

Answer: `[[1,2]]`

---

## 4. Solution

```python
class Solution:
    def combinationSum2(self, candidates: list[int], target: int) -> list[list[int]]:
        res, cur = [], []
        candidates.sort()

        def dfs(i, total):
            if total == target:                    # success first
                res.append(cur[:])
                return

            if i == len(candidates) or total > target:
                return

            cur.append(candidates[i])              # choose
            dfs(i + 1, total + candidates[i])      # explore: next equal number is allowed
            cur.pop()                              # undo

            while i + 1 < len(candidates) and candidates[i] == candidates[i + 1]:
                i += 1                             # jump past equal numbers

            dfs(i + 1, total)                      # explore: without any of them

        dfs(0, 0)
        return res
```

- **Success is checked first** because the last number can complete the target exactly when `i` runs out.
- The `while` stops on the **last** equal number, so `dfs(i + 1)` lands on the next different one.
- Changing `i` is safe, because each call has its own `i`.

---

## 5. Mistakes I made

| Mistake | What happened | Fix |
|---|---|---|
| No duplicate handling | `[[1,2], [1,2]]` | Sort + jump on skip |
| `while` **before** the take call | Take also jumped past 1b, so [1,1] was lost | Put it after the take call |
| Left `print(res)` in | Works, but an interviewer will notice | Delete prints before submitting |

---

## 6. Time and space

**Time = number of boxes × work in one box. Space = height of the tree.**

n = `len(candidates)`

### Depth

Each number is used at most once, so take and skip **both** move `i` forward. The depth is **n**, like Subsets. In Combination Sum it was target / min + n, because take stayed on the same `i`.

### How many boxes?

Each box splits into at most 2, so the most boxes per level are 1, 2, 4, ..., 2ⁿ.

**The rule:** two equal powers of 2 make the next one. k is just the level number.

```
2ᵏ + 2ᵏ  =  2 × 2ᵏ  =  2¹ × 2ᵏ  =  2ᵏ⁺¹
```

**Using it on 1 + 2 + 4 + 8:** borrow a 1 so the pairing can start, then give it back.

```
S + 1 = (1 + 1) + 2 + 4 + 8      1 + 1 = 2    (k = 0)
      =     (2  + 2) + 4 + 8     2 + 2 = 4    (k = 1)
      =          (4  + 4) + 8    4 + 4 = 8    (k = 2)
      =               (8  + 8)   8 + 8 = 16   (k = 3)
      =                   16

S = 16 − 1 = 15
```

**Total boxes = 2ⁿ⁺¹ − 1**, one less than the next power of 2. Drop the constants: O(2ⁿ).

### Time: O(n · 2ⁿ)

There are two ways to get there. Both are correct, so use whichever feels easier.

**Way 1: boxes × work in one box** (easier, use this in interviews)

One box does at most n work, for copying `cur` when it saves.

```
Total = 2ⁿ boxes × n work
      = O(n · 2ⁿ)
```

**Way 2 (another option): add the total of each job** (more exact)

| Job | Where | Most work |
|---|---|---|
| Calls | every box | 2ⁿ⁺¹ − 1 |
| Copying `cur[:]` | last level only | 2ⁿ · n/2 |

Why n/2? In a full tree, each number is taken in half of the subsets, so the average length of `cur` is n/2.

```
Total = (2ⁿ⁺¹ − 1)  +  (2ⁿ · n/2)
         calls          copying

      = O(2ⁿ)       +  O(n · 2ⁿ)      drop the constants
      = O(n · 2ⁿ)                     keep the bigger one
```

**Don't mix them:** (2ⁿ⁺¹ − 1) × (2ⁿ · n/2) is wrong, because the copying total already includes the boxes. Multiply by the work of **one** box, or add the totals.

- Sorting is O(n log n), which is much smaller, so it disappears.
- This is an **upper limit**. For `[1,1,2]`, target 3, the limit is 15 boxes and the real tree has 11.

### Space: O(n) extra

| What | Most | Big-O |
|---|---|---|
| Call stack | n + 1 calls on one path | O(n) |
| `cur` | n numbers | O(n) |

Not counting the output.

### How to say it in an interview

> Each number is either taken or skipped, so there are at most O(2ⁿ) calls, and copying an answer takes up to n. The time is O(n · 2ⁿ), and the extra space is O(n), not counting the output.

---

## 7. Compared with the earlier problems

| | Take | Skip | Depth | Time |
|---|---|---|---|---|
| Subsets | `i + 1` | `i + 1` | n | O(n · 2ⁿ) |
| Combination Sum | **`i`** | `i + 1` | D = target / min + n | O(D · 2ᴰ) |
| Combination Sum II | `i + 1` | **jump past equals** | n | O(n · 2ⁿ) |

---

**Next:** LC 90 Subsets II (the same sort + jump, on plain Subsets)