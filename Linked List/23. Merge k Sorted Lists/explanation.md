# LC 23 — Merge K Sorted Lists (Hard)
 
**Category:** Linked List (heap version comes back in the Heap section)
 
Given an array of `k` linked lists, each sorted in ascending order, merge them into one sorted linked list and return it.
 
```
lists = [[1,4,5],[1,3,4],[2,6]]  →  [1,1,2,3,4,4,5,6]
lists = []                       →  []
lists = [[]]                     →  []
```
 
---
 
## Letters used below
 
- **k** = number of lists
- **n** = nodes per list (assume all lists are the same size, to keep the math simple)
- **N** = total nodes = **k · n**
 
---
 
## The helper: merge two sorted lists
 
Both solutions use this. Dummy node + tail, attach the smaller node each time, then attach whatever is left.
 
```python
def mergeList(self, l1, l2):
    dummy = ListNode()
    tail = dummy
 
    while l1 and l2:
        if l1.val < l2.val:
            tail.next = l1
            l1 = l1.next
        else:
            tail.next = l2
            l2 = l2.next
        tail = tail.next
 
    if l1:
        tail.next = l1
    if l2:
        tail.next = l2
 
    return dummy.next
```
 
**Cost:** walks both lists once → **O(len(l1) + len(l2))**. No new nodes, just relinking → O(1) extra space.
 
---
 
## Solution 1 — Merge one by one
 
**Idea:** merge list 0 into list 1, that result into list 2, and so on.
 
```python
class Solution:
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if len(lists) == 0:
            return None
 
        for i in range(1, len(lists)):
            lists[i] = self.mergeList(lists[i - 1], lists[i])
 
        return lists[-1]
 
    # + mergeList helper
```
 
### Time: O(k² · n) = O(k · N)
 
There are always **k − 1 merges**.
 
**Merge number j:**
- the merged result so far contains **j lists** → **j · n** nodes
- merged with **one new list** → **n** nodes
- a merge walks both → work = **j·n + n = (j + 1) · n**
 
| j | merged result so far | + new list | work |
|---|---|---|---|
| 1 | 1 list = n | n | 2n |
| 2 | 2 lists = 2n | n | 3n |
| 3 | 3 lists = 3n | n | 4n |
| ... | | | |
| k − 1 | (k−1) lists = (k−1)n | n | kn |
 
```
total = 2n + 3n + ... + kn
      = n × (2 + 3 + ... + k)
```
 
**Summing 1 + 2 + ... + k** — pair first and last:
 
```
1 + 2 + 3 + 4 + 5 + 6       (k = 6)
(1+6) + (2+5) + (3+4)  =  7 + 7 + 7  =  21
```
 
Each pair = **k + 1**, there are **k/2** pairs → `1 + 2 + ... + k = k(k + 1) / 2`
 
Our sum starts at 2, so subtract the 1:
 
```
2 + 3 + ... + k  =  k(k + 1)/2 − 1  ≈  k²/2   (for big k)
 
total ≈ n · k²/2  →  drop the ½  →  O(k² · n)  =  O(k · N)
```
 
**Check with k = 4:** by hand `2n + 3n + 4n = 9n` · by formula `n × (4·5/2 − 1) = 9n` ✓
 
**Per node:** the first list's nodes get walked in **every** merge → **k − 1 times**.
 
**How to say it in an interview:** "The merged result keeps growing, so nodes from early lists get re-walked in every later merge. The first list is walked about k times, so it's O(k · N)."
 
### Space: O(1) extra — just relinking nodes.
 
---
 
## Solution 2 — Pairwise (divide and conquer) ⭐
 
**Idea:** merge in rounds. Each round, pair up the lists (0+1, 2+3, ...) and merge each pair. An unpaired last list is merged with `None` (= just itself). Repeat until one list is left.
 
```python
class Solution:
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if not lists or len(lists) == 0:
            return None
 
        while len(lists) > 1:
            mergedLists = []
            for i in range(0, len(lists), 2):
                l1 = lists[i]
                l2 = lists[i + 1] if (i + 1) < len(lists) else None
                mergedLists.append(self.mergeList(l1, l2))
            lists = mergedLists
        return lists[0]
 
    # + mergeList helper
```
 
### Time: O(kn · log k) = O(N log k)
 
**Cost of one round:** every node is in exactly one merge → **kn** (= N) per round.
 
**Number of rounds:** the number of **lists** halves each round:
 
```
k → k/2 → k/4 → ... → 1   =   log k rounds
```
 
```
total = kn per round × log k rounds  =  O(kn log k)  =  O(N log k)
```
 
**Per node:** each node is walked once per round → **log k times**.
 
⚠️ It's **log k**, not log n — the halving happens to the number of **lists**, not the number of nodes.
 
### Space: O(k) — the `mergedLists` list holds up to k/2 list heads.
 
---
 
## Side by side
 
Written with the same letters:
 
| Approach | Time | Each node walked | Space |
|---|---|---|---|
| One by one | O(**k** · kn) | **k** times | O(1) |
| Pairwise | O(**log k** · kn) | **log k** times | O(k) |
 
Both have **kn** (every node). The only difference is how many times each node gets walked: **k vs log k**.
 
**With numbers** — k = 8 lists, n = 10 nodes each (N = 80):
 
| Approach | Work |
|---|---|
| One by one | 20 + 30 + ... + 80 = **350** |
| Pairwise | 3 rounds × 80 = **240** |
 
With k = 1000, one by one is about **50× slower** (k/2 ÷ log k ≈ 500 ÷ 10).
