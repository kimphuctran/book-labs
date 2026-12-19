# Can an accurate pooled forecast mislead both sites?

Two plants share a risk score for lots that will require rework. Each of five score levels (10%, 30%, 50%, 70% and 90%) contains 10,000 synthetic lots in total. The fraction assigned to plant A is the same at every score. At each level, the observed frequency exceeds the forecast at A and falls below it at B by the same number of percentage points.

Run `python lab.py --csv results.csv`. The signed gap equals the event rate minus the mean score. Expected calibration error (ECE) averages the absolute within-bin gaps using the bin frequencies. The Brier score averages the squared error against individual binary outcomes.

1. Reconstruct the event counts for the 30% bin at both sites. How can both sites show calibration error while the combined audit shows zero?
2. Run `python lab.py --share-a 75`. Predict the pooled ECE first. Which quantities changed solely because the site mixture changed?
3. Try `python lab.py --gap 0` and compare the pooled Brier score with its default value. Explain why the two pooled audits cannot reveal the site-specific discrepancies.
4. Suppose a second inspection pays for itself at a rework probability of 35%. Which sites would warrant inspection for a 30% score under the default synthetic frequencies? Discuss how sampling error would affect this conclusion.

These deliberately balanced counts make cancellation visible. A real audit also needs enough labelled examples at each site, an account of missing outcomes and a test period separate from any recalibration data.
