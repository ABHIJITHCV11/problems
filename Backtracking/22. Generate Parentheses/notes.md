# LC 22: Generate Parentheses

**Difficulty:** Medium | **Category:** Backtracking | **Pattern:** Two choices with rules | **Solved:** 1 Jan 2027 (learned from the code, then wrote it from memory, accepted)

**Problem:** Given `n`, return every valid string of `n` pairs of parentheses.

```
n = 2   →   "(())", "()()"
```

Valid means every `)` closes a `(` that came before it. `())(` is not valid.

**In one line:** Add `(` while you have some left; add `)` only if something is open.

> ## Remember this
>
> **Rule 1: `opened < n` → can add `(`**
> **Rule 2: `closed < opened` → can add `)`**
>
> Two separate `if`s, not `if / else`: we want to try **both**.

---

## 1. Solution

```python
class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        res, cur = [], []

        def dfs(opened, closed):             # how many ( and ) used so far
            if len(cur) == 2 * n:            # all slots full
                res.append("".join(cur))
                return

            if opened < n:                   # rule 1: still have ( left
                cur.append("(")
                dfs(opened + 1, closed)
                cur.pop()

            if closed < opened:              # rule 2: something is open to close
                cur.append(")")
                dfs(opened, closed + 1)
                cur.pop()

        dfs(0, 0)
        return res
```

- `opened` / `closed` need no undo: `opened + 1` makes a new number, like `total` in Combination Sum.
- Don't name it `open`: that's a built-in Python function.

---

## 2. The tree for n = 2

```
(empty)
└── (
    ├── ((
    │   └── (()
    │       └── (())   save
    └── ()
        └── ()(
            └── ()()   save
```

Nothing wrong ever gets built.

| At | Can't add | Because |
|---|---|---|
| empty | `)` | closed 0, opened 0: nothing to close |
| `((` | `(` | opened = 2 = n: none left |
| `()` | `)` | closed 1, opened 1: nothing to close |

---

## 3. Why not `if / else`?

With `else`, Python runs only one. Once the first `if` is true, the `else` is skipped, **even after we come back and pop**.

```
if / else                          two ifs

(                                  (
└── ((  → (())   save              ├── ((  → (())   save
    ) never tried                  └── ()  → ()()   save
```

For n = 3, `if / else` gives 1 answer instead of 5.

> `if / else` = pick one. Two `if`s = try both. Backtracking always tries everything that's allowed.

Same as take/skip in Subsets: take, come back, then skip **as well**.

---

## 4. What this problem teaches: rules while building

Before making a move, ask "is it still legal?", so nothing invalid is ever built.

| Problem | The rule |
|---|---|
| Generate Parentheses | don't close what isn't open |
| Palindrome Partitioning | only cut if the piece is a palindrome |
| N Queens | only place where it's safe |
| Word Search | only step onto the matching letter |

---

## 5. My recipe for any backtracking problem

Don't draw the whole tree every time. Think about:

1. **Base case:** when is it complete? Save and return.
2. **Choices:** what can I add at this step?
3. **Rules:** when is each choice allowed?
4. **Append, explore, pop** for each one.

Draw a tiny tree only if you can't see the rules yet, or when the output is wrong.

---

## 6. Time and space

- **Time: O(n · 4ⁿ)** upper limit: 2 choices for each of 2n slots → 2²ⁿ = 4ⁿ strings, 2n characters each. The rules make the real count much smaller.
- **Extra space: O(n)**: the path is 2n deep.

---

## 7. Interview explanation

> I fill one character at a time and count how many opens and closes I've used. If all 2n characters are filled, I save and return. Otherwise, if I still have opens left, I add one, recurse, and pop it. Then, if there's an unclosed open, I add a close, recurse, and pop it.

Order to say it in: what one call does → when I save → what choices I have → undo.
