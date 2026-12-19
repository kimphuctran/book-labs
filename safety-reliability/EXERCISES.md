# How much redundancy survives a shared fault?

A simulated inspection station sends a lot for review when at least *k* of *n* channels flag it. A channel misses 3% of problematic lots and flags 0.5% of normal lots. An unnecessary review costs one unit. By default a miss costs 100 units and 1% of lots are problematic.

Run `python lab.py --csv results.csv`. The two error columns condition on different classes. Only the expected cost column weights the class proportions.

1. For the one-out-of-two rule, derive the miss and false-positive probabilities under independence. Explain why adding a second sensor can increase workload.
2. Hold each channel’s marginal error *p* fixed. A shared shock with probability *s = cp* makes all channels wrong. On the remaining lots use independent error probability *(p − s)/(1 − s)*. Check that the marginal error remains *p*. Why is *c* generally different from pairwise correlation?
3. Compare the voting rules across the four shared fractions. Identify the point where all four have the same performance and explain the result.
4. Run `python lab.py --miss-cost 1000` and `python lab.py --demand 0.001`. For each scenario, rank rules by cost and by conditional miss probability. Report any reversal.

The synthetic calculation applies one shared fraction to each class separately. It omits repair, ageing, installation costs and uncertainty in the rates. A cost ranking alone cannot establish that a design meets a safety requirement.
