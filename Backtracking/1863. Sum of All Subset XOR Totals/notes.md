# LC 1863: Sum of All Subset XOR Totals

**Difficulty:** Easy | **Category:** Backtracking | **Pattern:** Take / Skip | **Solved:** 26 Dec 2026 (after learning the solution)

**Problem:** Find the XOR of every subset of `nums`, then add them all up.

**In one line:** Going down we make the subsets, going up we sum them.

---

## 1. Subarray vs subset

| | Subarray | Subset |
|---|---|---|
| Rule | Must be contiguous | Any elements, gaps allowed |
| `[1,3]` from `[1,2,3]`? | No | Yes |
| How many | n(n + 1) / 2 | 2ⁿ (including the empty one) |
| For n = 4 | 10 | 16 |

**Why n(n + 1) / 2:** the first element starts n subarrays, the next starts n - 1, ... the last starts 1.
So the total is n + (n - 1) + ... + 1.

**Why 2ⁿ:** each element has 2 choices, take or skip, so every element doubles the count.

**Where the doubling comes from:**

Every box splits into two: one where you take the element, and one where you skip it. So each element doubles the number of boxes.

---

## 2. The take / skip tree

At each level, ask one question about one element: take it or skip it?

Left = take, right = skip. Example: `[1, 2, 3]`

```
                             []
                   /                    \
1?               [1]                     []
              /       \               /      \
2?        [1,2]       [1]           [2]       []
          /   \      /   \         /   \     /   \
3?  [1,2,3] [1,2] [1,3]  [1]    [2,3]  [2]  [3]   []
```

- Each box is "what's in my bag right now". `[]` is an empty bag, not an element.
- Only the **bottom row** holds the finished subsets.
- One path from top to bottom = one subset.
- Nothing is missed: every subset is some set of take/skip answers.
- Nothing repeats, as long as the elements are different. With `[2,2]`, the subset `[2]` appears twice. This problem counts both.

---

## 3. Warm-up: sum of all subset sums

Same idea with `+`, which is easier to follow.

```python
def subsetSum(nums):
    def dfs(i, total):
        if i == len(nums):                  # decided on everything
            return total                    # this subset's sum

        take = dfs(i + 1, total + nums[i])  # add it
        skip = dfs(i + 1, total)            # don't add it

        return take + skip                  # add both sides

    return dfs(0, 0)
```

### Example: `[5, 1, 6]`

**Going down: build each subset's sum** (each box is `total`)

```
                               0
                       /               \
5?             5                               0
           /       \                       /       \
1?     6               5               1               0
     /   \           /   \           /   \           /   \
6? 12      6       11      5       7       1       6       0
```

**Going up: add the subsets together** (each box is what the call returns)

```
                               48
                       /               \
               34                              14
           /       \                       /       \
       18              16              8               6
     /   \           /   \           /   \           /   \
   12      6       11      5       7       1       6       0
```

### The two returns

| Where | Returns | Meaning |
|---|---|---|
| Base case, `i == len(nums)` | `total` | The sum of **one** subset |
| Every other call | `take + skip` | The sum of **all** subsets below it |

`take` and `skip` are just numbers once their calls finish.

---

## 4. What is XOR?

`^` in Python. Compare bit by bit: **same = 0, different = 1**.

```
  5  =  1 0 1
  1  =  0 0 1
  -----------
  ^     1 0 0  =  4
```

- `x ^ 0 = x`, so we start from 0
- `x ^ x = 0`

XOR of the subset `[5,1,6]`: 5 ^ 1 = 4, then 4 ^ 6 = **2**

---

## 5. Solution

Same function as the warm-up. Only the "take" step changes from `+` to `^`.
`take + skip` stays `+`, because we want the **sum** of all the XORs.

```python
class Solution:
    def subsetXORSum(self, nums: list[int]) -> int:

        def dfs(i, xor):

            if i == len(nums):
                return xor

            take = dfs(i + 1, xor ^ nums[i])
            skip = dfs(i + 1, xor)

            return take + skip

        return dfs(0, 0)
```

### Check: `[5, 1, 6]`

| Subset | [5,1,6] | [5,1] | [5,6] | [5] | [1,6] | [1] | [6] | [] |
|---|---|---|---|---|---|---|---|---|
| **XOR** | 2 | 4 | 3 | 5 | 7 | 1 | 6 | 0 |

Total = 2 + 4 + 3 + 5 + 7 + 1 + 6 + 0 = **28**

---

## 6. Easy to mix up

- `i == len(nums)` means nothing is left to decide. For `[5,1]`, `i = 2` is already the base case.
- `xor ^ nums[i]` builds one subset. `take + skip` adds different subsets.
- No undo step is needed here, because `xor ^ nums[i]` makes a new number and leaves `xor` unchanged.

---

## 7. Complexity

**n = `len(nums)`**, the number of elements in the input. For `[5,1,6]`, n = 3.

**Time = number of boxes × work per box. Space = the longest path down, not the whole tree.**

### Time: O(2ⁿ)

`dfs` runs once for every box in the tree, and each level doubles:

| Level | 0 | 1 | 2 | 3 | Total |
|---|---|---|---|---|---|
| Boxes (n = 3) | 1 | 2 | 4 | 8 | 15 |

To add them up, borrow a 1, let every level pair up (2ᵏ + 2ᵏ = 2ᵏ⁺¹), then give the 1 back:

```
S + 1 = (1) + 1 + 2 + 4 + 8
      =     2   + 2 + 4 + 8
      =         4   + 4 + 8
      =             8   + 8
      =                 16

S = 16 − 1 = 15
```

- **Number of calls:** 2ⁿ⁺¹ − 1 exactly. 2ⁿ alone is only the last level.
- **Work per call:** one XOR and one addition at most, so O(1).

```
Total = (2ⁿ⁺¹ − 1) × O(1)
      = 2 · 2ⁿ − 1
      = O(2ⁿ)            drop the constants
```

### Space: O(n)

| What | Exact count | Big-O | For n = 3 |
|---|---|---|---|
| Call stack (each call holds its own `i` and `xor`) | n + 1 calls at the deepest point | O(n) | 4 |

**Isn't `xor` O(1)?** Yes, one `xor` is O(1). But every open call keeps its own, because it still needs it for the skip side. On the all-take path of `[5,1,6]`, 4 of them are alive at once:

```
dfs(0, xor=0)            still open, holds 0
  dfs(1, xor=5)          still open, holds 5
    dfs(2, xor=4)        still open, holds 4
      dfs(3, xor=2)      base case, holds 2
```

O(1) per call × (n + 1) open calls = **O(n)**

**What about bits?** XOR never needs more bits than the biggest number in `nums`. The numbers here are small (at most 20, so 5 bits), so each one counts as O(1).

**Why n + 1 calls?** `i` goes from 0 to n: one call to decide each element, plus one for the base case.

**Why not all 2ⁿ⁺¹ − 1 calls?** Python goes down one path at a time. The take side finishes and closes before the skip side starts.

### Compared with LC 78 Subsets

| | Time | Extra space | Why |
|---|---|---|---|
| LC 1863 (XOR) | O(2ⁿ) | O(n) | Each leaf returns a number, nothing to copy |
| LC 78 (Subsets) | O(n · 2ⁿ) | O(n) | Each leaf copies a list of up to n elements |

### How to say it in an interview

> There are 2 choices per element, so the recursion tree has O(2ⁿ) calls with constant work in each. The time is O(2ⁿ), where n is the length of nums. The space is O(n) for the recursion stack.

---

**Next:** LC 78 Subsets