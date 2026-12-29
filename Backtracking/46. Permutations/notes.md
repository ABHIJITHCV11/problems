# LC 46: Permutations

**Difficulty:** Medium | **Category:** Backtracking | **Pattern:** Loop + used | **Solved:** 29 Dec 2026 (learned from the code, then rewritten from memory)

**Problem:** Return all the orderings of `nums` (all numbers are different).

**In one line:** Fill the spots one by one. At each spot, try every unused number.

> ## Remember this
>
> **For every free number: pick it, let `dfs` fill the rest, unpick it.**
>
> Pick, mark, go deeper, pop, unmark.

---

## 1. Solution

```python
class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        used = [False] * len(nums)
        res, cur = [], []

        def dfs():
            if len(cur) == len(nums):        # every spot is filled
                res.append(cur[:])
                return

            for i in range(len(nums)):       # try every number for this spot
                if used[i]:                  # already in cur
                    continue

                cur.append(nums[i])          # choose
                used[i] = True

                dfs()                        # explore: fill the next spot

                cur.pop()                    # undo both
                used[i] = False

        dfs()
        return res
```

### Two lines I missed the first time

| Missing | What happens for `[1,2,3]` |
|---|---|
| The `used` check | 27 lists, including [1,1,1] |
| The base case | `[]`, nothing is ever saved |
| Both | Recursion never stops: `RecursionError` |

**Fix:** write save and stop first, before the loop.

---

## 2. The tree

```
                             [ _ _ _ ]
                       /         |         \
         [ 1 _ _ ]           [ 2 _ _ ]           [ 3 _ _ ]
          /     \             /     \             /     \
    [ 1 2 _ ] [ 1 3 _ ] [ 2 1 _ ] [ 2 3 _ ] [ 3 1 _ ] [ 3 2 _ ]
        |         |         |         |         |         |
    [ 1 2 3 ] [ 1 3 2 ] [ 2 1 3 ] [ 2 3 1 ] [ 3 1 2 ] [ 3 2 1 ]
```

- Each level fills one spot.
- Each branch is one turn of the `for` loop.
- 3 × 2 × 1 = 6 answers = **n!**

---

## 3. How the loop and the returns work

The loop is just the same lines written several times:

```
i = 0:  if 1 is free: pick 1, dfs(), unpick 1
i = 1:  if 2 is free: pick 2, dfs(), unpick 2
i = 2:  if 3 is free: pick 3, dfs(), unpick 3
```

It is take/skip with n choices instead of 2. When a `dfs()` returns, Python carries on with the next line.

### The `[1]` block with every return

```
dfs#1  cur=[]
│ i=0: pick 1 → [1]
│
│   dfs#2  cur=[1]
│   │ i=0: 1 used, skip
│   │ i=1: pick 2 → [1,2]
│   │
│   │   dfs#3  cur=[1,2]
│   │   │ i=0: 1 used, skip
│   │   │ i=1: 2 used, skip
│   │   │ i=2: pick 3 → [1,2,3]
│   │   │
│   │   │   dfs#4  cur=[1,2,3]
│   │   │   │ full → SAVE [1,2,3]
│   │   │   ↩ return
│   │   │
│   │   │ back at i=2: pop 3 → [1,2]
│   │   │ loop finished
│   │   ↩ return
│   │
│   │ back at i=1: pop 2 → [1]
│   │ i=2: pick 3 → [1,3]
│   │
│   │   dfs#3  cur=[1,3]          (a new call)
│   │   │ i=0: 1 used, skip
│   │   │ i=1: pick 2 → [1,3,2]
│   │   │
│   │   │   dfs#4  cur=[1,3,2]
│   │   │   │ full → SAVE [1,3,2]
│   │   │   ↩ return
│   │   │
│   │   │ back at i=1: pop 2 → [1,3]
│   │   │ i=2: 3 used, skip
│   │   │ loop finished
│   │   ↩ return
│   │
│   │ back at i=2: pop 3 → [1]
│   │ loop finished
│   ↩ return
│
│ back at i=0: pop 1 → []
│ i=1: pick 2 → [2]   ... the same thing again
```

1. **Two ways to return:** `cur` is full, or the loop finished.
2. **After a return, you are back at the same `i`.** Pop first, then the loop moves to the next `i`.
3. **Every call has its own `i`**, and every pop also sets `used[i] = False`.

`i` is the index, not the number: `i = 1` means `nums[1]`, which is 2.

---

## 4. Compared with Subsets

| | Subsets | Permutations |
|---|---|---|
| Question | in or out? | which number goes next? |
| Branches | 2 calls | a `for` loop |
| Skip call | yes | none, the loop moving on is the skip |
| Can go back to earlier numbers? | no | yes, so [2,1] is possible |
| Needs `used`? | no | yes, because we go back |

---

## 5. Time: O(n · n!)

**Time = boxes × work in each box.** It is a short way to add up the work of every box.

### Work in each box: n

| Box | What it does | Work |
|---|---|---|
| Not full | loop checks all n numbers | n |
| Full | copies n numbers | n |

The `dfs()` calls inside the loop are other boxes, already counted on their own.

### Number of boxes: O(n!)

| n | Boxes per level | Total | n! | Total ÷ n! |
|---|---|---|---|---|
| 3 | 1 + 3 + 6 + 6 | 16 | 6 | 2.67 |
| 4 | 1 + 4 + 12 + 24 + 24 | 65 | 24 | 2.71 |
| 5 | 1 + 5 + 20 + 60 + 120 + 120 | 326 | 120 | 2.72 |

n grows, but the last column stays **under 3**. So 3 is a constant, not n.

**Why under 3?** Read n = 4 from the bottom up:

```
24      bottom row = n!
24      ÷ 1        (1 choice was left)
12      ÷ 2        (2 choices)
 4      ÷ 3        (3 choices)
 1      ÷ 4        (4 choices)
```

As parts of n!:

```
1  +  1  +  1/2  +  1/6  +  1/24  + ...     our tree
1  +  1  +  1/2  +  1/4  +  1/8   + ...     bigger, just halving
```

1 + 1/2 + 1/4 + ... never goes past 2, so the bottom line is always under 1 + 2 = 3. Ours is smaller still.

### Put together

```
Total = (under 3 · n!) boxes × n work
      = O(n · n!)                       drop the 3
```

**Check, n = 3:** 16 boxes × 3 = 48.

**Why do some solutions say O(n² · n!)?** They count n levels with n! boxes each. That is a safe but loose limit, because the top rows are tiny.

---

## 6. Space: O(n) extra

**Space = only what is alive at one moment.**

| What | Size |
|---|---|
| Call stack | n + 1 calls on one path |
| `cur` | n |
| `used` | n |

They add up to about 3n, so **O(n)**.

- **The loop does not make it deeper.** Its turns run one after another, and each one closes before the next starts. The loop makes the tree wider (time), not deeper (space).
- **Output:** `res` holds n! lists of n numbers, so O(n · n!). NeetCode's O(n · n!) space is this output.

### How to say it in an interview

> There are n! permutations, and each box does n work, so the time is O(n · n!). The extra space is O(n) for the recursion stack, cur and used, not counting the output.

---

## 7. Another way: insert into every position

Solve the smaller list first, then insert the first number everywhere:

```
permute([2,3])  gives  [2,3] and [3,2]

insert 1 into [2,3]:   [1,2,3]  [2,1,3]  [2,3,1]
insert 1 into [3,2]:   [1,3,2]  [3,1,2]  [3,2,1]
```

Good to know, but the `used` version is the one to learn. It can reject a bad choice while building, which Permutations II and N Queens need.

---

**To do:** write it again from memory tomorrow

**Next:** LC 17 Letter Combinations (the same loop, no `used`)