# Artificial Intelligence for Smart Manufacturing: Methods, Applications, and Challenges

Editor · Kim Phuc Tran  
Springer · 2023 · Springer Series in Reliability Engineering

[Book at Springer](https://link.springer.com/book/10.1007/978-3-031-30510-8) · [Launch experiment](https://kimphuctran.github.io/book-labs/smart-manufacturing/) · [Python model](lab.py) · [Exercises](EXERCISES.md) · [BibTeX](book.bib)

## Which lots should get the last inspection slots?

Nine lots differ in defect probability, inspection cost and the consequences of release. Compare ranking by probability with ranking by expected savings.

[![Inspection policy experiment at its default settings](preview.webp)](https://kimphuctran.github.io/book-labs/smart-manufacturing/)

With three inspection slots the probability rule selects A, B and C for an expected total cost of 427.00. The savings rule selects D, E and G for 200.78.

At three slots, compare expected escapes and total cost. Explain why a policy that misses more defective lots can cost less.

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

Print ISBN 978-3-031-30509-2 · eBook ISBN 978-3-031-30510-8 · [DOI 10.1007/978-3-031-30510-8](https://doi.org/10.1007/978-3-031-30510-8)

The credited names apply to the book. This independent teaching example uses synthetic data. It does not reproduce the book text or report findings from its chapters.

[All companion labs](https://kimphuctran.github.io/book-labs/) · [Books and edited proceedings](https://sites.google.com/view/kim-phuc-tran#h.xxx9knt3r6xg)
