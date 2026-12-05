Yes, you've got it. All three of your points are right, and the third one answers the question I asked earlier.

1. Why the negatives have to go first: in this algorithm, the minus sign is a flag that means "this number was seen." A number that was negative to begin with would look like a flag nobody set. Clearing them out first (to n+1) means every minus sign in step 2 was put there deliberately.

2. return n + 1: correct. If 1..n are all present, every slot gets marked, so the first missing one is n+1.

3. The "hole": that's the key insight, and it's why the answer is always in [1, n+1]:

There are n slots, and n numbers trying to fill the values 1..n.
Every value that's useless (≤ 0, > n, or a duplicate) uses up a number without filling a slot.
So at least one value in 1..n is left unmarked, which is your hole, and the answer is ≤ n.
If nothing is wasted, 1..n are all filled, and the answer is n+1.

This bound is what makes the trick possible: you only care about n possible answers, so the array's own n slots are enough to record them. That's the "index as hashmap" pattern: when values fall in 1..n, the indexes become your set, so you get O(1) extra space.