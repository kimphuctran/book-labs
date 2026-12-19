# Which cases deserve an expert review?

A textile inspection team can review up to 30 of 74 decisions. Each case consumes one slot. Review replaces the automatic decision and costs 0.10 units. The table gives hypothetical conditional error rates for these two routes.

| Check | Cases | Machine error | Expert error | Loss per error |
|---|---:|---:|---:|---:|
| Label | 24 | 42% | 18% | 1 |
| Seam | 18 | 23% | 8% | 6 |
| Alignment | 20 | 9% | 3% | 30 |
| Shade | 12 | 36% | 41% | 2 |

Run `python lab.py --csv results.csv`. The four middle columns count reviewed cases in each category. Errors and total cost are expectations. Savings are measured against automatic decisions on all cases.

1. Compute the net value of a review as the drop in error probability times the loss per error, less the fee. Rank categories by this value and by estimated machine error.
2. With the default capacity, which ranking averts more errors? Which avoids more cost? Identify the cases behind the difference.
3. Try `python lab.py --budget 74` and `python lab.py --fee 2`. Why can some review slots remain unused? Which rule forces a review even when the expected benefit is negative?
4. Prove the positive-benefit ranking is optimal here by exchanging two equal-duration cases. Give an example where varying review times invalidate that argument.

The comparison assumes fixed error rates for each category, equal review times and no queue interactions. In deployment, expert performance observed only on deferred cases could be a biased estimate for the entire queue.
