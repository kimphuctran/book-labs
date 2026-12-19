# Detecting a persistent shift

A gauge reports the deviation from a target in units of the known standard deviation. Which chart would recognise a small increase sooner while keeping nuisance alarms infrequent?

## Run the experiment

Use Python 3.10 or later in this directory.

```sh
python lab.py --csv results.csv
python lab.py --shift 0.3 --trials 3000 --horizon 4000 --seed 321
python -m unittest -v
```

Each independent trial starts at zero. Readings are independent Gaussian draws with unit variance. Their mean is either zero or the selected shift from the first observation. Both charts see the same readings. The trial seed resets across conditions so comparisons use matched noise.

| Rule | Upper signal |
|---|---|
| Shewhart | The current reading reaches 2.78 |
| CUSUM | The running statistic reaches 4.08, starting at zero and updating as `max(0, previous + reading − 0.5)` |

The output reports the mean of `min(T, horizon)`, where T is the first signal time. A path without a signal contributes the full horizon and increments the censoring count. The Monte Carlo standard error describes variation in this capped mean. The two means within a condition are paired, so their separate standard errors alone do not quantify uncertainty in their difference.

## Investigate

1. At the defaults, the two in-control capped means are about 378 and 375 readings. Compare the censoring counts before judging their similarity. For the Shewhart rule, use its probability of signalling on each reading to derive the mean of the capped geometric distribution. Check your answer against the simulation.
2. With a shift of 0.75, one run gives means of 48.66 for Shewhart and 13.47 for CUSUM. Explain how successive moderate readings can trigger the second rule. Try a shift of 3 and compare again.
3. Shorten the horizon to 50. Which comparison becomes least informative? Record a paired difference per trial and calculate its standard error across trials.

The thresholds are illustrative. Estimated baselines, autocorrelation, two-sided monitoring and shifts occurring after prolonged operation would require separate calibration.
