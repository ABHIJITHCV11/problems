# LC 78: Subsets

**Difficulty:** Medium | **Category:** Backtracking | **Pattern:** Take / Skip | **Solved:** 26 Dec 2026 (with hints)

**Problem:** Return all the subsets of `nums` (all elements are different).

**In one line:** Same take/skip tree as LC 1863, but each leaf saves a list instead of returning a number.

> ## Remember this: choose, explore, undo, explore
>
> ```python
> cur.append(nums[i])   # choose
> dfs(i + 1)            # explore (with it)
> cur.pop()             # undo
> dfs(i + 1)            # explore (without it)
> ```
>
> Keep **one shared list** and undo each change. This is the take/skip shape and the best practice.
>
> In the loop style (Permutations, N-Queens) it becomes:
> for each option: choose, explore, undo.
>
> When saving an answer, save a **copy**: `ans.append(cur[:])`

---

## 1. The tree

Left = take, right = skip. Example: `[1, 2]`

```
                      []
               /              \
1?           [1]              []
            /    \           /    \
2?      [1,2]    [1]       [2]     []
         save    save      save    save
```

Answer: `[[1,2], [1], [2], []]`

- The top `[]` means nothing is decided yet. The bottom `[]` is the real empty subset.
- At `i == len(nums)`, save and return. The take/skip lines below never run.

---

## 2. Best practice: append + pop

```python
class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        ans = []
        cur = []

        def dfs(i):
            if i == len(nums):
                ans.append(cur[:])    # save a copy
                return

            cur.append(nums[i])       # choose
            dfs(i + 1)                # explore
            cur.pop()                 # undo

            dfs(i + 1)                # skip

        dfs(0)
        return ans
```

### Watch `cur` for `[1, 2]`

| Action | `cur` | Saved |
|---|---|---|
| append 1 | [1] | |
| append 2 | [1,2] | [1,2] |
| pop 2, then skip 2 | [1] | [1] |
| pop 1, then skip 1 | [] | |
| append 2 | [2] | [2] |
| pop 2, then skip 2 | [] | [] |

**Why `pop()`?** The skip side must start with the list exactly as it was before the take.

---

## 3. Why `cur[:]` and not `cur`?

`ans.append(cur)` saves a link to the list, not what is in it right now. The list keeps changing afterwards.

| Save at this moment | `append(cur)` | `append(cur[:])` |
|---|---|---|
| `cur` = [1,2] | [[1,2]] | [[1,2]] |
| `cur` = [1] | [[1], [1]] | [[1,2], [1]] |
| `cur` = [2] | [[2], [2], [2]] | [[1,2], [1], [2]] |
| `cur` = [] | [[], [], [], []] | [[1,2], [1], [2], []] |

It is like sharing a live Google Doc vs sending a PDF of it.

**Rule:** if the list will change later, save a copy. `cur[:]`, `cur.copy()` and `list(cur)` all do the same thing.

---

## 4. My first working version: a new list each time

```python
class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        ans = []

        def dfs(i, res):
            if i == len(nums):
                ans.append(res)
                return

            take = res + [nums[i]]    # new list, res is unchanged
            skip = res

            dfs(i + 1, take)
            dfs(i + 1, skip)

        dfs(0, [])
        return ans
```

| | New list each time | append + pop |
|---|---|---|
| Lists used on the way down | A new one for every take | One shared list |
| Undo needed? | No | Yes, `pop()` |
| Copy when saving? | No, nobody changes it later | Yes, `cur[:]` |
| Extra space | O(n²), the lists along one path | O(n) |

Same tree and same time. **Use append + pop by default.**

---

## 5. Mistakes I made

| Mistake | Why it is wrong | Fix |
|---|---|---|
| `take = res.append(x)` | `append` changes the list and returns `None` | `res + [x]`, or append then pop |
| `skip = res` after appending | Not a copy, just a second name for the same list | Undo with `pop()` first |
| `ans` never created | Nowhere to save | `ans = []` outside `dfs` |
| `return dfs(0, [])` | `dfs` returns nothing here | Call `dfs`, then `return ans` |

---

## 6. Complexity

**n = `len(nums)`**, the number of elements in the input. For `[1,2,3]`, n = 3.

**Time = number of boxes × work per box. Space = the longest path down, not the whole tree.**

### How many boxes?

Each level doubles: S = 1 + 2 + 4 + ... + 2ⁿ

Borrow a 1, let every level pair up (2ᵏ + 2ᵏ = 2ᵏ⁺¹), then give the 1 back. For n = 2:

```
S + 1 = (1) + 1 + 2 + 4
      =     2   + 2 + 4
      =         4   + 4
      =             8

S = 8 - 1 = 7
```

**Total boxes = 2ⁿ⁺¹ − 1**

- 2ⁿ alone is only the **last level** (the finished subsets).
- We **add** the levels, so the powers do not add up. Powers add only when multiplying: 2¹ × 2² = 2³, but 2¹ + 2² = 6.

### Time: O(n · 2ⁿ)

| Work | Where | Exact count | Big-O | For n = 3 |
|---|---|---|---|---|
| `dfs` calls | every box | 2ⁿ⁺¹ − 1 | O(2ⁿ) | 15 |
| Copying `cur[:]` | last level only | 2ⁿ · n/2 | O(n · 2ⁿ) | 12 |

**Calls:** 2ⁿ⁺¹ − 1 = 2 · 2ⁿ − 1. Drop the constant 2 and the -1, so we say O(2ⁿ).

**Copying:** it happens only at the last level, and most subsets are shorter than n. So "n per copy" is an upper limit, not the exact cost.

- Number of copies: 2ⁿ, one per subset
- Size of each copy: up to n, and n/2 on average
- Exact total: 2ⁿ · n/2 (number of copies × average size)

**Putting it together:** calls and copying are separate jobs, so we **add** them.

```
Total = (2ⁿ⁺¹ − 1)  +  (2ⁿ · n/2)
         calls          copying

      = O(2ⁿ)       +  O(n · 2ⁿ)      drop the constants
      = O(n · 2ⁿ)                     keep the bigger one
```

- **Multiply** when one thing happens for each of another (n elements for each copy).
- **Add** when two jobs are separate (calls, plus copying).

### Space: O(n) extra

| What | Exact count | Big-O | For n = 3 |
|---|---|---|---|
| Call stack | n + 1 calls at the deepest point | O(n) | 4 |
| `cur` | at most n elements | O(n) | 3 |

**Why n + 1 calls and not n?** `i` goes from 0 to n, and that is n + 1 values. There is one call to decide each of the n elements, plus one more for the base case. For n = 3:

```
dfs(0)              decide element 0
  dfs(1)            decide element 1
    dfs(2)          decide element 2
      dfs(3)        base case: save and return
```

**Why not all 2ⁿ⁺¹ − 1 calls?** Python goes down one path at a time. The take side finishes and its calls close before the skip side starts, so only the calls on the current path are open.

**Total:** (n + 1) + n = 2n + 1. Drop the constants, so we say **O(n)**.

### `cur` vs `ans`

| | What it holds | Exact size | Big-O | For n = 3 |
|---|---|---|---|---|
| `cur` | the **one** subset being built right now | at most n | O(n) | 3 |
| `ans` | **all** the finished subsets | 2ⁿ · n/2 elements | O(n · 2ⁿ) | 12 |

Every element copied by `cur[:]` ends up in `ans`, so the size of `ans` equals the copying count.

**How to find the size of `ans`:** ask how many subsets each element appears in. For `[1,2,3]`:

| Element | Subsets that contain it | Count |
|---|---|---|
| 1 | [1], [1,2], [1,3], [1,2,3] | 4 |
| 2 | [2], [1,2], [2,3], [1,2,3] | 4 |
| 3 | [3], [1,3], [2,3], [1,2,3] | 4 |

Total = 4 + 4 + 4 = 12. Each element is taken in half of the subsets (2ⁿ / 2), and there are n elements, so the total is 2ⁿ · n/2.

**Which space to quote?**

- **Extra space, O(n):** what the algorithm needs to work (call stack + `cur`)
- **Including the output, O(n · 2ⁿ):** that plus `ans`

In an interview, say both.

### How to say it in an interview

> There are 2ⁿ subsets, and copying each one takes up to n steps, so the time is O(n · 2ⁿ), where n is the length of nums. The extra space is O(n) for the recursion stack and the current list, or O(n · 2ⁿ) including the output.

### Compared with LC 1863

| | Time | Extra space |
|---|---|---|
| LC 1863 (XOR) | O(2ⁿ) | O(n) |
| LC 78 (Subsets) | O(n · 2ⁿ) | O(n) |

LC 1863 returns a number at each leaf, so there is nothing to copy.

---

## To do

- [ ] Write the append + pop version from memory

**Next:** LC 39 Combination Sum (same tree, but a number can be taken more than once)