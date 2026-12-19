# Explaining a sensor alert in context

High motor temperature may be ordinary at high load. An engineer wants to know which reading triggered review, how far it departed from its reference and whether the reference represented the actual operating point.

## Run the experiment

Use Python 3.10 or later in this directory.

```sh
python lab.py --threshold 9 --csv results.csv
python lab.py --threshold 12
python -m unittest -v
```

The six synthetic cases in `READINGS` contain load fraction L, temperature in degrees Celsius and vibration in mm/s. The fixed reference assumes half load throughout. The adjusted reference uses the observed L.

| Channel | Reference mean | Scale |
|---|---|---|
| Temperature | 40 + 30 L | 2 °C |
| Vibration | 0.6 + 2 L | 0.25 mm/s |

Subtract each reference mean and divide by its scale to obtain a signed residual. Sum both squared residuals to compute the score. Scores at or above the threshold prompt review. The CSV retains the signed residuals, which distinguish high from low readings.

## Investigate

1. Recalculate both scores for the high-load reading. The rounded results are 60.56 and 0.10. Identify the assumption that changes the alert.
2. For the mixed case the adjusted score is 10.25. Replace the temperature by its expected value while holding the load and vibration fixed. Verify the drop in score equals the reported temperature contribution. Repeat for vibration. Does the largest contribution identify a physical cause?
3. Examine the cold case in the CSV. Explain what a chart of squared contributions alone would conceal. Compare review lists at thresholds 9 and 12.
4. Model a load sensor that reads 0.1 below the true load. Write down which two residuals this would change and by how much. Propose a separate check for the load sensor.

These reference curves, scales and thresholds are illustrative. Real deployment requires validation across operating regimes, assessment of residual dependence and independent evidence about faults. An arithmetic contribution identifies what the scoring rule used.
