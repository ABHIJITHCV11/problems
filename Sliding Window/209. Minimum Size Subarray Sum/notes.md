# LC 76 — Minimum Window Substring (Hard)

**Category:** Sliding Window (variable size, **minimize**, with counts)

Given strings `s` and `t`, return the **shortest substring of `s`** that contains **every character of `t`, including duplicates**. If none exists, return `""`.

```
s = "ADOBECODEBANC", t = "ABC"   →  "BANC"
s = "a",             t = "a"     →  "a"
s = "a",             t = "aa"    →  ""     (need two a's, only one exists)
```

---

## Letters used below

- **n** = length of `s`
- **m** = length of `t`
- **k** = number of **different** letters in `t` = number of keys in `d1` (at most 52: upper + lower case)

---

## When is a window valid?

Not just "every letter appears" — every letter needs **enough copies**:

```
for every char c in d1 (t's counts):   d2[c] >= d1[c]
```

`t = "AAB"` → `d1 = {A: 2, B: 1}`

| Window | Counts | Valid? |
|---|---|---|
| `"ABA"` | A: 2, B: 1 | ✅ |
| `"AB"` | A: 1, B: 1 | ❌ only one A |
| `"AABBX"` | A: 2, B: 2, X: 1 | ✅ extra letters are fine |

The window can have **more** than `t` needs and extra letters. It just can't have **less** of anything.

`d2.get(c, 0) < d1[c]` handles both cases in one check: letter missing (counts as 0) or not enough copies.

### dict counting syntax

```python
d1[c] = d1.get(c, 0) + 1      # get(key, default) — key first, default second
```

---

## Solution 1 — Brute force

**Idea:** check every substring — every start `l`, every end `r`. For each start, stop at the first valid window.

```python
class Solution:
    def minWindow(self, s: str, t: str) -> str:
        d1, d2 = {}, {}
        for c in t:
            d1[c] = d1.get(c, 0) + 1

        def is_valid():
            for c in d1:
                if d2.get(c, 0) < d1[c]:
                    return False
            return True

        min_len, res = float('inf'), ''
        for l in range(len(s)):
            d2.clear()                           # fresh counts for every start
            for r in range(l, len(s)):
                d2[s[r]] = d2.get(s[r], 0) + 1
                if is_valid():
                    if r - l + 1 < min_len:
                        min_len = r - l + 1
                        res = s[l:r + 1]
                    break                        # first find for this l = shortest for this l
        return res
```

`is_valid()` is the **same function as in Solution 2** — no argument. It reads `d2` directly. `d2.clear()` empties the same dict for each new start (instead of making a new one), so `is_valid()` always sees the current counts.

**Two improvements over the naive version** (same as my LC 424 brute force):
1. **Build `d2` as `r` grows** — each new `r` adds just one letter, no rebuild per substring.
2. **`break` once valid** — for a fixed `l`, a longer window is only longer, never shorter. The first valid `r` is the best for that `l`.

**Time: O(n² · k)** — n starts × up to n steps × `is_valid` loops over k keys.
**Space: O(1)** — dicts hold at most 52 letters.

---

## Solution 2 — Sliding window + `is_valid()`

**Idea:** don't restart for every `l`. Grow `r`; once the window is valid, **shrink from the left while it stays valid**, recording the answer each time.

```python
class Solution:
    def minWindow(self, s: str, t: str) -> str:
        d1, d2 = {}, {}
        for c in t:
            d1[c] = d1.get(c, 0) + 1

        def is_valid():
            for c in d1:
                if d2.get(c, 0) < d1[c]:
                    return False
            return True

        l, min_len, res = 0, float('inf'), ''
        for r in range(len(s)):
            d2[s[r]] = d2.get(s[r], 0) + 1

            while is_valid():                    # shrink while still valid (minimize, like LC 209)
                if r - l + 1 < min_len:
                    min_len = r - l + 1
                    res = s[l:r + 1]
                d2[s[l]] -= 1                    # the letter, not the index
                l += 1

        return res
```

**In words:** grow `r` until the window is valid, then shrink from the left as far as you can while it stays valid.

### Why `while`, not `if`? Does removing one letter make it invalid?

**Not always.** It only becomes invalid if the removed letter was **needed**. If it was **extra** (not in `t`, or a spare copy), the window stays valid and gets shorter — a better answer.

`s = "XXXABC"`, `t = "ABC"` — when `r` reaches `C`:

| shrink | removed | window | valid? | action |
|---|---|---|---|---|
| — | — | XXXABC | ✅ | record 6 |
| 1 | X (extra) | XXABC | ✅ | record 5 |
| 2 | X (extra) | XABC | ✅ | record 4 |
| 3 | X (extra) | ABC | ✅ | record **3** |
| 4 | A (**needed**) | BC | ❌ | stop |

With `if`, you'd stop after one X and miss `"ABC"`.

**One line:** removing an **extra** letter keeps it valid → keep going. Removing a **needed** one breaks it → stop.

**Time: O(n · k)** — `l` and `r` each move at most n times (≤ 2n steps), but each `is_valid()` costs k.
**Space: O(1)**

Should pass on LeetCode (k ≤ 52 → about 2 × 10⁵ × 52 ≈ 10⁷ ops), but slow in Python. In an interview, the O(1) check is expected.

### Same shape as LC 209

| | LC 209 | LC 76 |
|---|---|---|
| Add | `cur_sum += nums[r]` | `d2[s[r]] += 1` |
| Valid when | `cur_sum >= target` | `is_valid()` |
| Shrink | `cur_sum -= nums[l]` | `d2[s[l]] -= 1` |

### My first working sliding version (flag style)

Same algorithm — `while True` + `flag` + `break` is just `while is_valid():` written out.

```python
class Solution:
    def minWindow(self, s: str, t: str) -> str:
        min_len, d1, l, res = float('inf'), {}, 0, ''
        d2 = {}

        for c in t:
            d1[c] = d1.get(c,0) + 1

        for r in range(len(s)):
            d2[s[r]] = d2.get(s[r],0) + 1

            while True:                       # keep shrinking while the window stays valid
                flag = 1                      # assume the window is correct
                for k,v in d1.items():
                    if (r - l + 1 < len(t)) or (k not in d2) or (d2[k] < d1[k]):
                        flag = 0              # window is invalid

                if flag == 0:                 # invalid → stop shrinking, go grow r
                    break

                if r - l + 1 <= min_len:      # valid → record, then shrink
                    min_len = r - l + 1
                    res = s[l:r+1]
                d2[s[l]] -= 1
                l+=1
        return res
```

---

## Solution 3 — Sliding window + O(1) check (`have` / `need`) ⭐

`is_valid()` is slow because it re-checks **every letter of `t`** each time. Instead, **keep a running score**.

- **`need`** = how many **different letters** `t` has → `len(d1)`
- **`have`** = how many of those letters are **fully satisfied** right now (`d2[c] >= d1[c]`)
- **Valid ⟺ `have == need`** → one comparison → O(1)

Only **one letter changes** at a time, so only that letter can change the score.

```python
class Solution:
    def minWindow(self, s: str, t: str) -> str:
        d1, d2 = {}, {}
        for c in t:
            d1[c] = d1.get(c, 0) + 1

        have, need = 0, len(d1)
        l, min_len, res = 0, float('inf'), ''

        for r in range(len(s)):
            c = s[r]
            d2[c] = d2.get(c, 0) + 1
            if c in d1 and d2[c] == d1[c]:      # this letter JUST became satisfied
                have += 1

            while have == need:                 # valid → record, then shrink
                if r - l + 1 < min_len:
                    min_len = r - l + 1
                    res = s[l:r + 1]
                d2[s[l]] -= 1
                if s[l] in d1 and d2[s[l]] < d1[s[l]]:   # this letter JUST stopped being satisfied
                    have -= 1
                l += 1

        return res
```

Compared to Solution 2, only **three lines are new**: `have, need`, the `have += 1` check, and the `have -= 1` check.

### The two rules

**Adding → `have` goes up only on exactly equal (`==`).**
Count each letter **once**, at the moment it reaches its target. With `d1 = {A: 2}`:
- A: 1 → 2 → just reached target → `have += 1` ✓
- A: 2 → 3 → already satisfied, extra copy → no change

With `>=`, the extra copy would be counted again and `have` would be wrong.

**Removing → `have` goes down only when it drops below (`<`).**
- Removing an **extra** copy (3 → 2, target 2) → still satisfied → no change
- Removing a **needed** copy (2 → 1, target 2) → broken → `have -= 1`

Same "extra vs needed" idea as the `"XXXABC"` table — now tracked by a number.

### Trace: `s = "AAB"`, `t = "AB"`

`d1 = {A: 1, B: 1}` → `need = 2`

| step | letter | d2 | rule | have | valid? | action |
|---|---|---|---|---|---|---|
| r=0 add | A | A:1 | 1 == 1 → just satisfied | 1 | no | grow |
| r=1 add | A | A:2 | 2 ≠ 1 → extra copy | 1 | no | grow |
| r=2 add | B | A:2, B:1 | 1 == 1 → just satisfied | **2** | yes | record "AAB" (3) |
| shrink | A | A:1, B:1 | 1 < 1? no → was extra | 2 | yes | record "AB" (**2**) |
| shrink | A | A:0, B:1 | 0 < 1 → needed | 1 | no | stop |

Answer: **"AB"** ✓

### Complexity

- Building `d1`: loop over `t` once → **m**
- Window loop: `r` moves n times. `l` only moves forward and never passes `r` → at most **n** moves in total across all the `while` loops (amortized — count how far `l` travels in total, not how often the `while` runs). Each move is O(1).
- Total: m + 2n → **O(n + m)**
- **Space: O(1)** — dicts hold at most 52 letters.

---

## All solutions side by side

| # | Version | `d2` | Validity check | Time | Space |
|---|---|---|---|---|---|
| 1 | Brute force (with `break`) | **rebuilt** for every `l` | loops over `d1` (k) | O(n² · k) | O(1) |
| 2 | Sliding + `is_valid()` | kept, update edges only | loops over `d1` (k) | O(n · k) | O(1) |
| 3 | Sliding + `have == need` | kept, update edges only | one comparison | **O(n + m)** | O(1) |

- 1 → 2: stop throwing `d2` away.
- 2 → 3: make the check O(1). The window movement (≤ 2n steps) is the same in both.

| | Brute force | Sliding window |
|---|---|---|
| Outer loop | `for l` (every start) | `for r` (grow right) |
| Inner loop | `for r` from `l` | `while valid` (shrink left) |
| When valid | record, then `break` | record, then shrink |

---

## Edge cases

| s | t | Expected | Why |
|---|---|---|---|
| `"ADOBECODEBANC"` | `"ABC"` | `"BANC"` | Standard |
| `"a"` | `"a"` | `"a"` | Single char |
| `"a"` | `"aa"` | `""` | Duplicates in `t` — not enough copies |
| `"XXXABC"` | `"ABC"` | `"ABC"` | Several shrinks in one go (why `while`) |
| `"AAB"` | `"AB"` | `"AB"` | Extra copies — `==` vs `>=` |
| `"abc"` | `"d"` | `""` | Letter never appears |

---

## Bugs I hit along the way

- **`i - j + 1` instead of `j - i + 1`** (brute force) — since `j ≥ i`, `i - j + 1` is always ≤ 1, so `len < len(t)` was always true and every window was marked invalid. Had it in **two places** (check and `min_len` update).
- **`if flag == 1:` indented inside the `for k, v` loop** — decided validity per key, before all keys were checked.
- **`d2[l] -= 1`** — used the index instead of the letter. Should be `d2[s[l]]`.
- **`if` instead of `while` for the shrink** — one shrink isn't enough for a minimize problem.
- **`flag` computed once per `r`** — goes stale after a shrink; must re-check after every shrink.
- **`d1.get(0, d1[c])`** — key and default swapped, and `d1[c]` as default crashes with `KeyError`. Correct: `d1.get(c, 0)`.
- **Debug prints left in** — repeat mistake. Delete before submitting.
- The `r - l + 1 < len(t)` length check isn't needed — if every count is satisfied, the window is automatically at least `len(t)` long.

---

## My learnings

- **Valid = counts, not just presence:** `d2[c] >= d1[c]` for every letter in `t`.
- **Minimize template = LC 209's shape:** grow `r`; `while valid`: record, shrink `l`. Record **inside** the `while`.
- **`while`, not `if`** — removing an **extra** letter keeps the window valid; only removing a **needed** letter breaks it.
- **Brute force → sliding:** stop rebuilding `d2` for every start; just update the edges.
- **Sliding → O(1) check:** `have` / `need` running score. `==` on add (count each letter once), `<` on remove (only needed copies break it).
- **Amortized O(n):** `l` travels at most n in total, so the `while` inside the `for` is still O(n).
- **Plan that worked:** make my own code work → clean it into `is_valid()` → add the O(1) check on top.

## Pattern link

```python
for r in range(len(s)):
    add s[r]
    while window is valid:
        update answer with r - l + 1
        remove s[l]; l += 1
```

Minimize version. Compare: LC 209 (same shape, sum instead of counts). Maximize version (shrink while **invalid**, record after): LC 3, LC 424.