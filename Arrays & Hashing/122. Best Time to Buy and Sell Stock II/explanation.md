l isn't sitting on the lowest dip.

What l actually holds

Look at the last line: l = r runs on every iteration, no matter what. So at the start of each loop, l is always r − 1, which is just yesterday.

That means your code really does this:

profit += max(0, today − yesterday)   for every day

"Track the lowest dip" is Stock I (one transaction: keep the minimum so far). It's a different mental model, and it's slipping into this one. Your code doesn't track any low. It just collects every upward day.

So the cleaner way to write it is:

python
for i in range(1, len(prices)):
    if prices[i] > prices[i-1]:
        profit += prices[i] - prices[i-1]

Why collecting every up-day works

1. A long climb = the sum of its daily steps

Prices 1 → 3 → 4 → 7:

Buy at 1, sell at 7:          7 − 1               = 6
Daily up-steps:   (3−1) + (4−3) + (7−4) = 2 + 1 + 3 = 6

These are the same, because the middle terms cancel (+3 −3, +4 −4). So "sell and rebuy every day" on a climb gives exactly the same profit as one big trade from the bottom to the top. You don't need to find the exact low and high. The daily steps add up to it automatically.

2. Down-days are just skipped

On a drop, you hold nothing and add 0. That's the same as "sell at the peak, buy again at the next low."

3. You can't do better

Any trade, buy on day a and sell on day b, earns the sum of the daily changes between a and b, including the negative ones. The best possible total is to take every positive daily change and none of the negative ones, which is exactly what you're doing. That's the proof that this greedy approach is optimal.

Why it doesn't work in real life

It's not because everyone would be rich. It's because the algorithm sees the future.

On day r, it adds today − yesterday only if today was higher. In other words, it decides after the fact whether it "should have bought yesterday." In real life you have to decide whether to buy before you know tomorrow's price. This algorithm is perfect hindsight.

Real markets also have transaction fees, taxes, and spreads. Trading every day would get eaten by fees. That's a real LeetCode variant too: Stock with Transaction Fee (714), where this greedy breaks and you need DP.

Your restatement: "if there's a bigger high after the first high, that's the same as shifting l to r once, sell, then sell again." That's correct, and it's the telescoping idea from point 1. You'd figured it out, you just described it in terms of "dips."