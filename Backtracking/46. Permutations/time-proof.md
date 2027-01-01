# LC 46: Permutations — why the time is O(n! · n)

Worked out on the bus, 31 Dec 2026. Only the time part; space is in `notes.md`.

---

## 1. Each box does n work

| Box | What it does | Work |
|---|---|---|
| not full, like `[1]` | loop looks at all n numbers (skipping still means looking) | n |
| full, like `[1,2,3]` | copies n numbers into `res` | n |

Every box costs n, so **time = number of boxes × n**. The only question is how many boxes.

---

## 2. Boxes per level, n = 4

Level = how many numbers are in `cur`.

| Level | Looks like | Boxes | Choices each |
|---|---|---|---|
| 0 | `[]` | 1 | 4 |
| 1 | `[1]` | 1 × 4 = 4 | 3 |
| 2 | `[1,2]` | 4 × 3 = 12 | 2 |
| 3 | `[1,2,3]` | 12 × 2 = 24 | 1 |
| 4 | `[1,2,3,4]` | 24 × 1 = 24 | 0, save |

Boxes × choices gives the next level's boxes.

### Why levels 3 and 4 are both 24 (not 3! = 6)

Level 3 picks 3 numbers **out of 4**, not out of 3. One number is left out, and it can be any of the four: 4 groups × 3! = 24. That is P(4, 3) = 4 × 3 × 2.

At level 3 only one number is left, so each box has exactly one child: `[1,2,3] → [1,2,3,4]`. One in, one out, the count stays 24.

The copy is not a new level. It happens inside the level 4 box, which then returns.

```
L0    L1    L2     L3      L4

[] ── 1 ─┬─ 12 ─┬─ 123 ── 1234
         │      └─ 124 ── 1243
         ├─ 13 ─┬─ 132 ── 1324
         │      └─ 134 ── 1342
         └─ 14 ─┬─ 142 ── 1423
                └─ 143 ── 1432

boxes:   1      3      6       6        (× 4 branches: 4, 12, 24, 24)
```

Where lines split, the level grows. Where they go straight, it stays the same.

---

## 3. The pattern

| Level | Boxes |
|---|---|
| 0 | 1 |
| 1 | n |
| 2 | n(n−1) |
| 3 | n(n−1)(n−2) |
| n−1 | n! |
| n | n! |

Boxes at level k = n! ÷ (n − k)! (this is P(n, k)).

Going up from the bottom you divide by 1, 2, 6, 24... :

```
n! + n! + (n!/2 + n!/6 + n!/24 + ...)
```

---

## 4. Worse Zeno

```
Zeno:      n!/2  +  n!/4  +  n!/8   + ...   never reaches n!
Bracket:   n!/2  +  n!/6  +  n!/24  + ...   even smaller steps
```

Same first step, then smaller steps every time. If Zeno can't reach n!, the bracket can't either.

```
Boxes = n! + n! + (worse Zeno, less than n!)  <  3 · n!
Time  = boxes × n  <  3 · n! · n  =  O(n! · n)
```

n = 4: 24 + 24 + 17 = 65 boxes, × 4 = 260 work.

---

## 5. Interview

> There are about n factorial boxes and each does n work, so it's O(n! · n).

If they ask why: the last two levels are n! each, and all the levels above shrink so fast they add up to less than one more n!.
