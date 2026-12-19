# Responsible Artificial Intelligence and Data Science: Second EAI International Conference, RAIDS 2026, Danang, Vietnam, March 10–12, 2026, Proceedings

Editors · Sébastien Thomassey · Kim Duc Tran · Frédéric Vanderhaegen · Kim-Phuc Tran  
Springer · Forthcoming 2027 · Lecture Notes of the Institute for Computer Sciences, Social Informatics and Telecommunications Engineering, vol. 728

[Book at Springer](https://link.springer.com/book/9783032471512) · [Launch experiment](https://kimphuctran.github.io/book-labs/raids-2026/) · [Python model](lab.py) · [Exercises](EXERCISES.md) · [BibTeX](book.bib)

## Which cases deserve a second opinion?

A team can check only a few model decisions. Compare a queue ordered by uncertainty with one ordered by the loss a reviewer could prevent.

[![Expert review experiment at its default settings](preview.webp)](https://kimphuctran.github.io/book-labs/raids-2026/)

With 30 review slots and a fee of 0.10, ranking by net benefit saves 42.00 cost units relative to automatic decisions. Ranking by uncertainty saves 2.16.

Find a budget where the queues differ. Which case enters each list first, and how much can review change its outcome?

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

Print ISBN 978-3-032-47151-2

The credited names apply to the book. This independent teaching example uses synthetic data. It does not reproduce the book text or report findings from its chapters.

[All companion labs](https://kimphuctran.github.io/book-labs/) · [Books and edited proceedings](https://sites.google.com/view/kim-phuc-tran#h.xxx9knt3r6xg)
