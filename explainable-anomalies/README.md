# Human-Centered Explainable Anomaly Detection for Smart Manufacturing in Industry 5.0: Theories, Applications and Case Studies

Editor · Kim Phuc Tran  
Springer · 2026 · Springer Series in Reliability Engineering

[Book at Springer](https://link.springer.com/book/10.1007/978-3-032-13657-2) · [Launch experiment](https://kimphuctran.github.io/book-labs/explainable-anomalies/) · [Python model](lab.py) · [Exercises](EXERCISES.md) · [BibTeX](book.bib)

## Is the motor faulty or just carrying a heavier load?

Temperature and vibration both depend on motor load. Score each reading against a fixed baseline, then account for the actual load. Each squared residual contributes points to the alert.

[![Explainable monitoring experiment at its default settings](preview.webp)](https://kimphuctran.github.io/book-labs/explainable-anomalies/)

For the high-load reading, accounting for load reduces the score from 60.56 to 0.10 points. For the mixed reading the score rises from 2.44 to 10.25.

Compare the high-load and mixed cases. Identify the channel contributing the most points. What additional observation would help you diagnose a cause?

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

Print ISBN 978-3-032-13656-5 · eBook ISBN 978-3-032-13657-2 · [DOI 10.1007/978-3-032-13657-2](https://doi.org/10.1007/978-3-032-13657-2)

The credited names apply to the book. This independent teaching example uses synthetic data. It does not reproduce the book text or report findings from its chapters.

[All companion labs](https://kimphuctran.github.io/book-labs/) · [Books and edited proceedings](https://sites.google.com/view/kim-phuc-tran#h.xxx9knt3r6xg)
