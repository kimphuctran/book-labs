# Same packet loss, different gaps

A machine reports once per second. Its dashboard marks a reading stale after four consecutive missing packets. Start a fresh monitoring window at the first transmission. The event of interest is at least one such gap wholly within two minutes.

Run `python lab.py --csv results.csv`. The first loss indicator has probability *p*. At each subsequent step the link repeats its previous state with probability *ρ* and otherwise draws a fresh Bernoulli outcome with loss probability *p*. The simulation inputs are hypothetical. The probabilities are calculated by recursion, with no Monte Carlo error.

1. Use the transition probabilities to show that the long-run mean loss fraction stays at *p* for each *ρ < 1*. Why is the expected count still six in the frozen-link case *ρ = 1*?
2. Compare persistence 0, 0.6 and 0.98. Explain why a higher chance of another loss after a missing packet need not mean a higher probability of any outage within a fixed horizon.
3. Run `python lab.py --window 1 --horizon 20`. Check the independent row against *1 − (1 − p)²⁰*. Repeat with `--window 21 --horizon 20`.
4. Try windows 3, 4 and 5. At persistence 0.6, quantify the change in outage probability for each extra second of tolerated staleness. Identify one consequence of delaying the alert.

The model has no retransmission, irregular sampling, payload corruption or upstream sensor failures. Whether a missing value causes harm depends on how the receiving system uses stale data.
