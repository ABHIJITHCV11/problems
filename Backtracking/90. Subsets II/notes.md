# LC 90: Subsets II

**Difficulty:** Medium | **Category:** Backtracking | **Pattern:** Take / Skip + skip duplicates | **Solved:** 29 Dec 2026 (independently)

**Problem:** Return all unique subsets of `nums`. `nums` can contain duplicates.

**In one line:** Subsets + sort + jump past equal numbers on skip.

---

## Solution

```python
class Solution:
    def subsetsWithDup(self, nums: list[int]) -> list[list[int]]:
        nums.sort()                        # equal numbers sit together
        cur, res = [], []

        def dfs(i):
            if i == len(nums):
                res.append(cur[:])
                return

            cur.append(nums[i])            # choose
            dfs(i + 1)                     # explore: next equal number is allowed
            cur.pop()                      # undo

            while i + 1 < len(nums) and nums[i] == nums[i + 1]:
                i += 1                     # jump past equal numbers

            dfs(i + 1)                     # explore without any of them

        dfs(0)
        return res
```

**Why the jump?** Once you skip a 2, skip all the 2s. Otherwise "skip the first, take the second" gives the same subset as "take the first, skip the second".

---

## Tree: `[1, 2, 2]`

```
[]
├── take 1: [1]
│   ├── take 2: [1,2]
│   │   ├── take 2: [1,2,2]       save
│   │   └── skip 2: [1,2]         save
│   └── skip both 2s: [1]         save
└── skip 1: []
    ├── take 2: [2]
    │   ├── take 2: [2,2]         save
    │   └── skip 2: [2]           save
    └── skip both 2s: []          save
```

6 subsets, not 8.

---

## Time and space

n = `len(nums)`. The worst case is when all the numbers are different, which is the full Subsets tree.

**Time: O(n · 2ⁿ)**

```
Total = (2ⁿ⁺¹ − 1)  +  (2ⁿ · n/2)
         calls          copying

      = O(n · 2ⁿ)
```

Sorting is O(n log n), much smaller, so it disappears.

**Extra space: O(n)** for the call stack (n + 1 calls) and `cur` (n numbers).

**Output: at most O(n · 2ⁿ)** for `res`. It is counted separately because every solution has to return it. Duplicates make it smaller.

| Input | Subsets | Boxes | Numbers in `res` |
|---|---|---|---|
| `[1, 2, 3]` | 8 | 15 | 12 |
| `[1, 2, 2]` | 6 | 11 | 9 |

---

## My notes

-