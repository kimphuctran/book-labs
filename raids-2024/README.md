# Responsible Artificial Intelligence and Data Science: First EAI International Conference, RAIDS 2024, Danang, Vietnam, October 22–24, 2024, Proceedings

Editors · Sébastien Thomassey · Kim-Phuc Tran · Frédéric Vanderhaegen · Tsan-Ming Choi  
Springer · 2026 · Lecture Notes of the Institute for Computer Sciences, Social Informatics and Telecommunications Engineering, vol. 673

[Book at Springer](https://link.springer.com/book/10.1007/978-3-032-14055-5) · [Launch experiment](https://kimphuctran.github.io/book-labs/raids-2024/) · [Python model](lab.py) · [Exercises](EXERCISES.md) · [BibTeX](book.bib)

## Can a calibrated score mislead both groups?

A risk model assigns the same probabilities to two groups. Look at outcomes within each group before deciding whether the pooled calibration score is informative.

[![Group calibration experiment at its default settings](preview.webp)](https://kimphuctran.github.io/book-labs/raids-2024/)

The pooled calibration error is zero. At each plant the error is eight percentage points. The signs cancel when the two sites have equal weight.

Identify the errors that cancel when the two groups are combined. Would the same cancellation survive a change in group proportions?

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

Print ISBN 978-3-032-14054-8 · eBook ISBN 978-3-032-14055-5 · [DOI 10.1007/978-3-032-14055-5](https://doi.org/10.1007/978-3-032-14055-5)

The credited names apply to the book. This independent teaching example uses synthetic data. It does not reproduce the book text or report findings from its chapters.

[All companion labs](https://kimphuctran.github.io/book-labs/) · [Books and edited proceedings](https://sites.google.com/view/kim-phuc-tran#h.xxx9knt3r6xg)
