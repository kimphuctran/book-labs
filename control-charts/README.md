# Control Charts and Machine Learning for Anomaly Detection in Manufacturing

Editor · Kim Phuc Tran  
Springer · 2022 · Springer Series in Reliability Engineering

[Book at Springer](https://link.springer.com/book/10.1007/978-3-030-83819-5) · [Launch experiment](https://kimphuctran.github.io/book-labs/control-charts/) · [Python model](lab.py) · [Exercises](EXERCISES.md) · [BibTeX](book.bib)

## Which chart detects a small change sooner?

A production measurement shifts upwards. Follow a one-sided Shewhart chart and a cumulative sum chart on paired synthetic streams. Each trial stops at 2,000 observations at the latest.

[![Statistical process control experiment at its default settings](preview.webp)](https://kimphuctran.github.io/book-labs/control-charts/)

At a shift of 0.75 standard deviations the estimated capped means are 48.66 observations for Shewhart and 13.47 for CUSUM. Compare the in-control rows and their Monte Carlo uncertainty first.

Use the zero-shift reference. Compare the in-control means with their Monte Carlo standard errors before interpreting a change in detection delay.

## Reproduce the example

In this folder, run the commands below with Python 3.10 or later. All imports are from the standard library.

```sh
python lab.py
python lab.py --csv results.csv
python -m unittest -v
python lab.py --help
```

Open `index.html` to use the experiment offline. Select **Pin comparison**, move a slider and compare the new bars with the black marks. **Reproduce this setting in Python** gives the command for the selected values. The CSV contains unrounded model outputs.

## Book record

Print ISBN 978-3-030-83818-8 · eBook ISBN 978-3-030-83819-5 · [DOI 10.1007/978-3-030-83819-5](https://doi.org/10.1007/978-3-030-83819-5)

The credited names apply to the book. This independent teaching example uses synthetic data. It does not reproduce the book text or report findings from its chapters.

[All companion labs](https://kimphuctran.github.io/book-labs/) · [Books and edited proceedings](https://sites.google.com/view/kim-phuc-tran#h.xxx9knt3r6xg)
