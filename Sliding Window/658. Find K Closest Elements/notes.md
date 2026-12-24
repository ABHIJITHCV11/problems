# LC 658 — Find K Closest Elements (Medium)

**Category:** Sliding Window + Binary Search
**Status:** ⏸ Parked — come back after revising Binary Search (the `r = m` template)

Given a **sorted** array `arr`, and integers `k` and `x`, return the `k` integers in `arr` closest to `x`, **sorted ascending**.

`a` is closer than `b` if:
- `|a − x| < |b − x|`, or
- `|a − x| == |b − x|` and `a < b` → **ties go to the smaller number**

```
arr = [1,2,3,4,5],   k = 4, x = 3   →  [1,2,3,4]
arr = [1,1,2,3,4,5], k = 4, x = -1  →  [1,1,2,3]
```

**Shape of the answer:** always **one contiguous block of k elements** (a fixed-size window of size k).

---

## Solution 1 — Binary search + expand outward ⭐ (learn this one)

### The idea in two steps

1. **Binary search** for the gap where `x` would sit (first index with `arr[i] >= x`).
2. **Grow outward** from that gap with two pointers. Each step, take whichever side is **closer** to `x`. On a **tie**, take the **left** (it's the smaller number). Stop at k elements.

```python
class Solution:
    def findClosestElements(self, arr: list[int], k: int, x: int) -> list[int]:
        # 1. binary search: first index with arr[i] >= x  (my template)
        l, r = 0, len(arr)
        while l < r:
            m = (l + r) // 2
            if arr[m] < x:
                l = m + 1
            else:
                r = m

        # 2. grow outward: window is arr[left+1 .. right-1]
        left, right = l - 1, l
        while right - left - 1 < k:              # window size < k
            if left < 0:                         # nothing left on the left side
                right += 1
            elif right >= len(arr):              # nothing left on the right side
                left -= 1
            elif x - arr[left] <= arr[right] - x:   # left is closer (or tie → smaller wins)
                left -= 1
            else:
                right += 1

        return arr[left + 1 : right]
```

### Step 1 — what the binary search finds

It's **not** about the tie-breaker. Its only job is to find the **gap where `x` would sit**.

"First index with `arr[i] >= x`" gives **two neighbours at once**:
- `l` → first element **≥ x** → closest from the right
- `l − 1` → last element **< x** → closest from the left

Matches my template: **while `arr[m] < x` go right, land on the first one that isn't** ("while T go right, land on the first F").

```
arr = [1, 2, 4, 5],  x = 3

index:   0   1   2   3
value:   1   2   4   5
             ↑   ↑
          left  right
         (l−1)   (l)
          3 would go here
```

**Searching for last `arr[i] <= x` also works** — same gap, found from the other side:

| Search for | You get | Then set |
|---|---|---|
| first `arr[i] >= x` | right neighbour | `left = l − 1, right = l` |
| last `arr[i] <= x` | left neighbour | `left = p, right = p + 1` |

### Step 2 — `left` and `right` are candidates, not slice edges

- `left` → **next candidate on the left side**
- `right` → **next candidate on the right side**
- Each step: compare the two, **take the closer one**, move that pointer one step outward.
- The window = elements **strictly between** them (neither candidate is in it).
- **At the start the window is empty** — it sits in the gap.

**Why start with both sides?** The closest element could be on **either side** of `x`. You don't know which yet, so both nearest neighbours start as candidates.

**The tie-breaker lives here, in `<=`** — when both sides are equally close, left wins (smaller number).

### Counting the window: `right − left − 1`

Just counting what's **between** two numbers:

```
left = 1, right = 4  →  between them: 2, 3  →  2 elements
right − left − 1 = 4 − 1 − 1 = 2  ✓
```

| Both ends counted | Both ends left out |
|---|---|
| `r − l + 1` (LC 3, 424, 209) | `right − left − 1` (here) |

### The slice: `arr[left + 1 : right]`

`+1` skips the left candidate; a slice's end is already excluded, so the right candidate is skipped too.

### Trace 1: `arr = [1,2,4,5]`, `k = 2`, `x = 3`

Binary search → `l = 2` → `left = 1`, `right = 2`.

| step | left candidate | right candidate | closer | take | move | `arr[left+1 : right]` |
|---|---|---|---|---|---|---|
| start | 2 (i=1) | 4 (i=2) | — | — | — | `arr[2:2]` = [] |
| 1 | 2 (dist 1) | 4 (dist 1) | tie → left | 2 | left → 0 | `arr[1:2]` = [2] |
| 2 | 1 (dist 2) | 4 (dist 1) | right | 4 | right → 3 | `arr[1:3]` = [2, 4] |

Size 2 → stop → `[2, 4]`

### Trace 2: `arr = [1,2,3,4,5]`, `k = 4`, `x = 3`

Binary search → index 2 (value 3) → `left = 1`, `right = 2`.

| step | compare left vs right | closer | move | window |
|---|---|---|---|---|
| 1 | 3−2 = 1 vs 3−3 = 0 | right | right → 3 | [3] |
| 2 | 3−2 = 1 vs 4−3 = 1 | tie → left | left → 0 | [2,3] |
| 3 | 3−1 = 2 vs 4−3 = 1 | right | right → 4 | [2,3,4] |
| 4 | 3−1 = 2 vs 5−3 = 2 | tie → left | left → −1 | [1,2,3,4] |

Size 4 → stop → `[1,2,3,4]` ✓

### Complexity

- Binary search: **O(log n)**
- Growing outward: exactly **k** steps, O(1) each → **O(k)**
- Slicing the answer: O(k)
- **Total: O(log n + k)** time, **O(1)** extra space
- No sort needed at the end — the window is already in order.

### Edge cases this handles

| Case | What happens |
|---|---|
| `x` smaller than everything | `l = 0` → `left = −1` → only right grows |
| `x` bigger than everything | `l = len(arr)` → `right` out of range → only left grows |
| `x` not in the array | Search still finds the gap |
| `k == len(arr)` | Grows until the whole array is the window |

---

## Solution 2 — Binary search on the window's start (for later)

There's another version: binary search directly for the **start index** of the window in `[0, n − k]`, comparing `x − arr[m]` against `arr[m + k] − x`.

- **Time: O(log(n − k) + k)** — almost the same speed as Solution 1.
- Clever but harder to see. **Learn Solution 1 first**, come back to this one later.

---

## Solution 3 — Heap (my first solution)

**Idea:** keep the k closest in a **max-heap by distance**. When the heap gets bigger than k, throw out the farthest.

```python
import heapq

class Solution:
    def findClosestElements(self, arr: list[int], k: int, x: int) -> list[int]:
        my_heap = []
        for i in range(len(arr)):
            heapq.heappush(my_heap, (-abs(arr[i] - x), -i))
            if len(my_heap) > k:
                heapq.heappop(my_heap)          # throws out the farthest (bigger number on ties)
        return sorted(arr[-i] for d, i in my_heap)
```

### Why `(-dist, -i)`

- Python only has a **min-heap** → the smallest tuple is on top and gets popped first.
- To keep the k **closest**, the **farthest** must be on top → negate the distance (max-heap trick).
- **Rule:** the heap type is the opposite of what you want to keep.

| Want | Heap type | Top of heap | Throw out when |
|---|---|---|---|
| k **largest** (Kth Largest) | min-heap | smallest kept | new > top |
| k **smallest** / closest | max-heap (negate) | biggest kept | new < top |

### The tie-break bug I almost had

Tuples are compared **left to right** — if the first elements tie, Python compares the second.

With `(-dist, i)`: on a tie, the **smaller index** is popped → throws out the smaller number ✗ (opposite of the rule).

`arr = [1,2,3,4,5]`, `k = 4`, `x = 3` → distances `2,1,0,1,2` → 1 and 5 tie at distance 2:

| Key | When 5 arrives, heap throws out | Result |
|---|---|---|
| `(-dist, i)` | `(-2, 0)` → the **1** | [2,3,4,5] ❌ |
| `(-dist, -i)` | `(-2, -4)` → the **5** | [1,2,3,4] ✓ |

**Fix:** negate the index too. `(-dist, -arr[i])` also works and is more direct.

Also: distance is `abs(arr[i] - x)` — **x**, not k (typo I made first).

### Why "push, then pop if too big"

The heap does the tie comparison for me — no hand-written tuple comparison to get wrong.

### Why `sorted` at the end

1. The problem requires ascending order.
2. **A heap is not sorted** — only the top is guaranteed to be the smallest; the rest is only partly ordered.
3. `arr[-i]` gets the value back because I stored `-i`.

### Complexity

- **n pushes**, each O(log k) (heap never holds more than k + 1) → n log k
- up to **n − k pops**, each O(log k) → at most n log k
- **sort the k results** → k log k

```
total = n log k + k log k = (n + k) log k
k ≤ n  →  (n + k) ≤ 2n  →  O(n log k)
```

**Space: O(k)** for the heap.

**Downside:** doesn't use the fact that the array is **sorted** — works the same on an unsorted array. That's the hint that Solutions 1 and 2 can be faster.

---

## Heap basics I learned here

- `import heapq` — its own module, **not** `from collections import heapq`.
  - `deque` and `defaultdict` are the ones from `collections`.
  - On LeetCode, `heapq` is already available.
- Python's `heapq` is a **min-heap** — smallest element on top.
- Heap elements can be `int`, `tuple`, or (technically) `list`:

| Element | Use when |
|---|---|
| `int` | Only the value matters (Kth Largest) |
| `tuple` | Priority + tie-break or extra data (this problem) |
| `list` | Avoid — mutable; changing one inside the heap silently breaks it |

- **Tie gotcha:** if the 2nd element must be compared and isn't comparable (e.g. `ListNode`) → `TypeError`. That's why Merge K Sorted Lists uses `(val, i, node)`.
- `heapq.heappushpop(h, item)` → push then pop the top in one call.
- `heapq.heapreplace(h, item)` → pop the top then push.

---

## All solutions side by side

| # | Approach | Time | Space | Uses sorted input? |
|---|---|---|---|---|
| 1 | Binary search + expand outward | **O(log n + k)** | O(1) | ✅ |
| 2 | Binary search on window start | O(log(n − k) + k) | O(1) | ✅ |
| 3 | Heap (my first solution) | O(n log k) | O(k) | ❌ |

---

## My learnings

- **Answer shape first:** always one contiguous block of k → fixed-size window.
- **Binary search finds the gap, not the answer.** The tie-breaker lives in the expand step (`<=`), not in the search.
- **`left`/`right` are candidates**, sitting just outside the window. Window starts **empty**.
- **Expand by closeness** — left wins only on ties (smaller number).
- **`right − left − 1`** = count of what's strictly between (both ends left out), vs `r − l + 1` (both ends counted).
- **Return `arr[left + 1 : right]`.**
- **Heap:** opposite heap type to what you keep; negate for a max-heap; tuples compare left to right — negate the tie-break field too.
- **Next time:** revise the `r = m` binary search template first, then this problem becomes just the expand loop.