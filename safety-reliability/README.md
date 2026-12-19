# Artificial Intelligence for Safety and Reliability Engineering: Methods, Applications, and Challenges

Editor · Kim Phuc Tran  
Springer · 2024 · Springer Series in Reliability Engineering

[Book at Springer](https://link.springer.com/book/10.1007/978-3-031-71495-5) · [Launch experiment](https://kimphuctran.github.io/book-labs/safety-reliability/) · [Python model](lab.py) · [Exercises](EXERCISES.md) · [BibTeX](book.bib)

## When do extra channels stop improving reliability?

An inspection system calls for a review when enough channels flag a lot. Compare voting rules as an increasing share of errors comes from a fault that affects every channel.

[![Common failures experiment at its default settings](preview.webp)](https://kimphuctran.github.io/book-labs/safety-reliability/)

With independent channel errors the two-out-of-three rule has expected loss of 27.20 per 10,000 lots. The single channel has expected loss of 349.50.

Compare the cost ranking with the miss-rate ranking. Then set the shared fraction to 100%. What happened to the value of redundancy?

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

Print ISBN 978-3-031-71494-8 · eBook ISBN 978-3-031-71495-5 · [DOI 10.1007/978-3-031-71495-5](https://doi.org/10.1007/978-3-031-71495-5)

The credited names apply to the book. This independent teaching example uses synthetic data. It does not reproduce the book text or report findings from its chapters.

[All companion labs](https://kimphuctran.github.io/book-labs/) · [Books and edited proceedings](https://sites.google.com/view/kim-phuc-tran#h.xxx9knt3r6xg)
