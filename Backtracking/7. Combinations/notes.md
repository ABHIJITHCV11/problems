# LC 77: Combinations

**Difficulty:** Medium | **Category:** Backtracking | **Pattern:** Take / Skip + fixed size | **Solved:** 28 Dec 2026 (independently, pruning learned after)

**Problem:** Return all combinations of `k` numbers chosen from 1 to `n`.

**In one line:** The Subsets tree, but save only when `cur` has exactly `k` numbers.

> ## Remember this
>
> - There is no `nums`, so `i` itself is the number. Start from `dfs(1)`.
> - **Save** when `len(cur) == k`
> - **Pruning (bonus):** stop when have + left < need

---

## 1. My solution

```python
class Solution:
    def combine(self, n: int, k: int) -> list[list[int]]:
        cur, res = [], []

        def dfs(i):
            if len(cur) == k:          # success first
                res.append(cur[:])
                return

            if i > n:                  # no numbers left
                return

            cur.append(i)              # choose
            dfs(i + 1)                 # explore
            cur.pop()                  # undo
            dfs(i + 1)                 # explore without i

        dfs(1)
        return res
```

**Why success first?** The last number can complete `cur` exactly when `i` goes past `n`.

---

## 2. Better: with pruning

**Pruning = not entering a branch that can't give an answer.** Only the stop condition changes:

```python
class Solution:
    def combine(self, n: int, k: int) -> list[list[int]]:
        cur, res = [], []

        def dfs(i):
            if len(cur) == k:                   # success first
                res.append(cur[:])
                return

            if len(cur) + (n - i + 1) < k:      # not enough numbers left
                return

            cur.append(i)                       # choose
            dfs(i + 1)                          # explore
            cur.pop()                           # undo
            dfs(i + 1)                          # explore without i

        dfs(1)
        return res
```

### Understanding the line

**"Even if I take every number that's left, will I reach k? If not, give up."**

| Part | Meaning |
|---|---|
| `len(cur)` | how many I have |
| `n - i + 1` | how many are left, from `i` to `n` |
| `k` | how many I need |

- **Why + 1?** `i` itself is still available. For n = 4, i = 3, the numbers left are 3 and 4, so 2. Same as `r - l + 1` for window size.
- **Why `<` and not `<=`?** If have + left is exactly k, taking everything still works.
- It also covers `i > n`, because then nothing is left.

### Examples: n = 4, k = 3

| `cur` | i | Have + left | Need | |
|---|---|---|---|---|
| [] | 1 | 0 + 4 = 4 | 3 | keep going |
| [] | 2 | 0 + 3 = 3 | 3 | keep going, must take all of them |
| [] | 3 | 0 + 2 = 2 | 3 | stop |
| [1] | 4 | 1 + 1 = 2 | 3 | stop |

### How to spot pruning

1. Write the working solution first.
2. Ask: **"Is there a point where this path can't win anymore?"**
3. Turn the answer into an `if`.

| Problem | Give up when |
|---|---|
| Combination Sum | `total > target` |
| Combinations | not enough numbers left |
| Generate Parentheses | more `)` than `(` |
| Word Search | the letter doesn't match |
| N Queens | the square is under attack |

---

## 3. The tree with pruning: n = 4, k = 2

```
[]
├── take 1: [1]
│   ├── take 2: [1,2]            ★ save
│   └── skip 2: [1]
│       ├── take 3: [1,3]        ★ save
│       └── skip 3: [1]
│           ├── take 4: [1,4]    ★ save
│           └── skip 4: stop
└── skip 1: []
    ├── take 2: [2]
    │   ├── take 3: [2,3]        ★ save
    │   └── skip 3: [2]
    │       ├── take 4: [2,4]    ★ save
    │       └── skip 4: stop
    └── skip 2: []
        ├── take 3: [3]
        │   ├── take 4: [3,4]    ★ save
        │   └── skip 4: stop
        └── skip 3: stop         only 4 is left, need 2
```

---

## 4. n choose k

**C(n, k) = the number of ways to pick k things from n, when order doesn't matter.** Here it is the number of answers.

Pick 2 numbers from 1 to 4:

1. In order: 4 choices, then 3, so 4 × 3 = 12
2. [1,2] and [2,1] are the same, so each pair was counted twice: 12 / 2 = **6**

Formula: n! / (k! · (n − k)!). Knowing the meaning is enough for interviews.

---

## 5. Time and space

### Time without pruning: O(k · 2ⁿ)

Each number is taken or skipped, so 2 choices, and the depth is n.

**Way 1: boxes × work in one box**

```
Total = 2ⁿ boxes × k to copy
      = O(k · 2ⁿ)
```

**Way 2: calls + copying**

```
Total = (2ⁿ⁺¹ − 1)  +  (C(n, k) · k)
         calls          copying

      ≤ (2ⁿ⁺¹ − 1)  +  (2ⁿ · k)       C(n, k) is never more than 2ⁿ
      = O(k · 2ⁿ)
```

- It is k, not n/2: every saved `cur` has exactly k numbers, so there is nothing to average.
- We copy C(n, k) times, not 2ⁿ times, because we save only when `len(cur) == k`.
- The number of calls is an upper limit, because branches stop once `cur` has k numbers.

### Time with pruning: O(n · C(n, k))

**Count the stars, multiply by the height.** With pruning, every branch we keep leads to an answer, so the work follows the answers.

| Star | Path | Steps |
|---|---|---|
| [1,2] | take 1, take 2 | 2 |
| [1,3] | take 1, skip 2, take 3 | 3 |
| [1,4] | take 1, skip 2, skip 3, take 4 | 4 |
| [2,3] | skip 1, take 2, take 3 | 3 |
| [2,4] | skip 1, take 2, skip 3, take 4 | 4 |
| [3,4] | skip 1, skip 2, take 3, take 4 | 4 |
| **Total** | | **20** |

No path is longer than n, because there are only n numbers to decide on.

```
Total = C(n, k) answers × n steps
      = 6 × 4 = 24, which covers the real 20
```

- **Stop boxes:** each is one step off a path we kept, so at worst they double the count. Big-O drops the 2.
- **Copying:** k per answer, and k ≤ n, so it is already covered.

**Deliveries:** with pruning, you walk only to the houses, so count houses × steps. Without it, you also walk every empty road, so you must count the whole map (2ⁿ).

### How much does pruning help?

| n, k | Answers | Boxes without | Boxes with |
|---|---|---|---|
| 4, 4 | 1 | 31 | 9 |
| 20, 20 | 1 | 2,097,151 | 41 |

The answers are the same. Pruning only saves wasted work.

### Space: O(n) extra

| What | Most | Big-O |
|---|---|---|
| Call stack | n + 1 calls on one path | O(n) |
| `cur` | k numbers, and k ≤ n | O(n) |

Same with or without pruning: it cuts how many paths there are, not how deep they go.

**Output:** C(n, k) answers with k numbers each = k · C(n, k).

### How to say it in an interview

> Each number is taken or skipped, so it's O(k · 2ⁿ) time and O(n) extra space. I can prune when there aren't enough numbers left. Then every path leads to one of the n choose k answers, so it becomes O(n · C(n, k)).

---

**Next:** LC 90 Subsets II (Subsets + sort + jump past equals)