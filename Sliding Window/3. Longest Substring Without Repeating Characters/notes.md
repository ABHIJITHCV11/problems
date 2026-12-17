# LC 3 — Longest Substring Without Repeating Characters (Medium)

**Category:** Sliding Window (variable size, maximize)

Given a string `s`, return the length of the longest substring with no repeating characters.

```
"abcabcbb" → 3   ("abc")
"bbbbb"    → 1   ("b")
"pwwkew"   → 3   ("wke")
""         → 0
```

## Files

| File | Solution |
|---|---|
| [`solution1.py`](solution1.py) | Brute force |
| [`solution2.py`](solution2.py) | Set with rebuild |
| [`solution3.py`](solution3.py) | Set, delete from l — `while` ⭐ |
| [`solution4.py`](solution4.py) | Set, delete from l — `if` |
| [`solution5.py`](solution5.py) | Dict with last index (jump) ⭐ |

---

## Two letters used everywhere below

- **n** = length of the string
- **m** = alphabet size = how many *different* characters could appear
  - lowercase only → 26
  - LC 3's real constraint (letters, digits, symbols, space) → ~95
  - same problem on an int array → unbounded, can be as big as n

**Why m matters:** a valid window has no repeats, so **a window can never be longer than m**.

---

## The key insight (why sliding window works at all)

Window is `l..r-1`, valid. Now `s[r]` is a duplicate of some index `dup` inside the window.

- Any substring that **starts anywhere in `l..dup`** and reaches `r` contains **both copies** → invalid.
- So all those start points are useless. The next start worth checking is **`dup + 1`**.

Every solution below moves `l` to `dup + 1`. They only differ in **how much work it costs to get there**.

---

## Solution 1 — Brute force

📄 [`solution1.py`](solution1.py)

**Idea:** try every start `i`. Extend `j` with a set until you hit a duplicate, then stop.

```python
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        max_len = 0
        for i in range(len(s)):
            seen = set()
            for j in range(i, len(s)):
                if s[j] in seen:
                    break
                seen.add(s[j])
                max_len = max(max_len, j - i + 1)
        return max_len
```

**Time: O(n · m)**, which is O(n²) when the alphabet is unbounded
- Outer loop: n starts.
- Inner loop: stops at the first duplicate, which happens within m + 1 steps (you can't have more than m distinct chars).
- n × m.

**Space: O(min(n, m))** for the set.

**Why it's slow:** the inner pointer `j` **resets** for every new `i`. That reset is what makes it quadratic.

> An even worse brute force checks every substring with `len(set(sub)) == len(sub)` → O(n³). Don't do that one.

---

## Solution 2 — Set with rebuild (slow, for understanding only)

📄 [`solution2.py`](solution2.py)

**Idea:** on a duplicate, find `dup`, jump `l = dup + 1`, then throw the set away and rebuild it from `l` to `r`.

```python
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        window = set()
        l = 0
        max_len = 0

        for r in range(len(s)):
            if s[r] in window:
                # 1. find where the old copy of s[r] is
                dup = l
                while s[dup] != s[r]:
                    dup += 1

                # 2. new window starts right after it
                l = dup + 1

                # 3. throw away the set and rebuild it from l to r
                window = set()
                for i in range(l, r + 1):
                    window.add(s[i])
            else:
                window.add(s[r])

            max_len = max(max_len, r - l + 1)

        return max_len
```

**Time: O(n · m)**

Worst case: `"abcabcabc..."` — after the window fills up, **every** character is a duplicate.

```
first m steps:      1 work each     →  m
remaining n − m:    m work each     →  (n − m) × m

total = m + (n − m) × m  →  O(n · m)
```

Check with `"abcabc"` (n = 6, m = 3): `3 + 3 × 3 = 12`

| r | char | duplicate? | new l | rebuild adds | work |
|---|---|---|---|---|---|
| 0 | a | no | 0 | — | 1 |
| 1 | b | no | 0 | — | 1 |
| 2 | c | no | 0 | — | 1 |
| 3 | a | yes | 1 | b, c, a | 3 |
| 4 | b | yes | 2 | c, a, b | 3 |
| 5 | c | yes | 3 | a, b, c | 3 |

(The `dup` search loop also costs up to m → about 2m per step, but constants drop → still O(n · m).)

**Space: O(min(n, m))**

**Why it's slow:** it pays for the characters that **stay** in the window — re-adding them again and again, even though they were already in the set.

---

## Solutions 3 & 4 — Set, delete from l (the main template) ⭐

**Idea:** on a duplicate, don't rebuild. Just remove from the left one by one until the duplicate is gone.

Solutions 3 and 4 are the **same algorithm**, written two ways.

### Solution 3 — `while` version (learn this one)

📄 [`solution3.py`](solution3.py)

```python
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        window = set()
        l = 0
        max_len = 0

        for r in range(len(s)):
            while s[r] in window:      # duplicate: shrink from the left until it's gone
                window.remove(s[l])
                l += 1
            window.add(s[r])           # window is valid now
            max_len = max(max_len, r - l + 1)

        return max_len
```

### Solution 4 — `if` version (my Aug 2026 solution)

📄 [`solution4.py`](solution4.py)

Same algorithm. `r` waits (doesn't move) while `l` catches up, so the `while` loop is spread across outer-loop iterations.

```python
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l, r, max_len = 0, 0, 0
        window = set()

        while r < len(s):
            if s[r] in window:
                window.remove(s[l])    # shrink one step, r stays put
                l += 1
            else:
                window.add(s[r])
                max_len = max(max_len, r - l + 1)
                r += 1

        return max_len
```

**Time: O(n)** (amortized) — for both Solution 3 and Solution 4

- One step can delete a lot (e.g. `"abcdefgg"`: the last `g` deletes 7 chars at once).
- But then all the steps before it deleted nothing.
- **`l` only moves forward and never passes `r`** → over the whole run, `l` moves at most n times → at most n removals.
- Total = n adds + n removals = **2n → O(n)**.
- For Solution 4: each loop iteration moves either `l` or `r` forward by 1. Each moves at most n times → at most 2n iterations.

**Space: O(min(n, m))**

**Why it's fast:** it pays only for the characters that **leave**, and each character leaves at most once.

### What "amortized" means

Look at the **total cost of the whole run**, not the cost of each step.

> ₹0, ₹0, ₹0, ₹0, ₹0, ₹0, then ₹700 on day 7 → one expensive day, but ₹700 total = ₹100/day on average.

Same here: some steps remove a lot, most remove nothing, but the **total** removals is at most n.

**Rule of thumb:** a `while` inside a `for` is only O(n²) if the inner pointer **resets**. Here `l` never resets → O(n).

---

## Solution 5 — Dict with last index (jump) ⭐

📄 [`solution5.py`](solution5.py)

**Idea:** remember each character's **last index**. On a duplicate inside the window, jump `l` straight to `dup + 1`. Never delete anything from the dict.

```python
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        last = {}          # char -> last index seen
        l = max_len = 0
        for r in range(len(s)):
            if s[r] in last and last[s[r]] >= l:   # duplicate is inside the current window
                l = last[s[r]] + 1                 # jump straight to dup + 1
            last[s[r]] = r
            max_len = max(max_len, r - l + 1)
        return max_len
```

The two cases:
- **`last[s[r]] >= l`** → old copy is inside the window → jump `l`.
- **Never seen, or `last[s[r]] < l`** → old copy is already outside the window → do nothing, window is still valid.

**Time: O(n)** — each `r` does O(1) work (one lookup, one compare, one assignment). `l` jumps without touching anything.

**Space: O(min(n, m))** — one key per *distinct* character. `"aaaa...a"` (a million a's) → dict has 1 entry.

### The `"abba"` trap ⚠️

Entries to the left of `l` go **stale** (the dict never deletes). The `>= l` check ignores them.

```
s = "abba"
r=0 'a' → last={a:0}, l=0
r=1 'b' → last={a:0,b:1}, l=0
r=2 'b' → dup at 1 ≥ l → l=2
r=3 'a' → last[a]=0, but 0 < l=2 → stale, DON'T jump
```

Without the check, `l` would jump **backwards** to 1, and `"bba"` would wrongly count as valid.

Same fix in one line: `l = max(l, last[s[r]] + 1)`

---

## All five side by side

| # | File | Approach | Time | Space | Pays for |
|---|---|---|---|---|---|
| 1 | `solution1.py` | Brute force | O(n · m) → O(n²) unbounded | O(min(n, m)) | Restarting `j` for every `i` |
| 2 | `solution2.py` | Set + rebuild | O(n · m) → O(n²) unbounded | O(min(n, m)) | Characters that **stay** (re-added every time) |
| 3 | `solution3.py` | Set + delete from l (`while`) | **O(n)** amortized | O(min(n, m)) | Characters that **leave** (each at most once) |
| 4 | `solution4.py` | Set + delete from l (`if`, r waits) | **O(n)** amortized | O(min(n, m)) | Same as 3 |
| 5 | `solution5.py` | Dict + jump | **O(n)** | O(min(n, m)) | Nothing extra — `l` jumps |

3, 4 and 5 are all O(n). 5 does fewer total operations because `l` doesn't walk through removed chars one by one.

**Which to use:** Solution 3 is the template (same shape as LC 424 and Minimum Window Substring). Solution 5 is the bonus trick for this problem.

---

## Edge cases to test

| Input | Expected | Why it's interesting |
|---|---|---|
| `""` | 0 | Empty string |
| `"a"` | 1 | Single char |
| `"bbbbb"` | 1 | All same — every step is a duplicate |
| `"abcdef"` | 6 | All distinct — no shrinking ever |
| `"abba"` | 2 | Stale index trap for Solution 5 |
| `"pwwkew"` | 3 | Answer isn't at the start |
| `" "` | 1 | Space is a character too |

## Common mistakes

- **Solution 3:** using `if` instead of `while` for the shrink (without the Solution 4 structure where `r` waits) → only removes one char, window can still have the duplicate.
- **Solution 5:** missing the `last[s[r]] >= l` check → `l` moves backwards on `"abba"`.
- **Window size:** it's `r - l + 1` (inclusive counting), not `r - l`.
- **Update `max_len` only when the window is valid** — after the shrink / jump, never before.

## Pattern link

Variable-size window, maximize:

```python
for r in range(len(s)):
    add s[r]
    while window is invalid:
        remove s[l]; l += 1
    update answer with r - l + 1
```

Same skeleton → LC 424 (Longest Repeating Character Replacement), LC 76 (Minimum Window Substring, minimize version).
