# Computational Techniques for Smart Manufacturing in Industry 5.0: Methods and Applications

Editors · Kim Phuc Tran · Zhenglei He  
CRC Press · 2025

[Book at CRC Press](https://www.routledge.com/Computational-Techniques-for-Smart-Manufacturing-in-Industry-50-Methods-and-Applications/Tran-He/p/book/9781032506203) · [Launch experiment](https://kimphuctran.github.io/book-labs/industry-5/) · [Python model](lab.py) · [Exercises](EXERCISES.md) · [BibTeX](book.bib)

## How much delay would you accept to space out heavy jobs?

Six orders share a workstation. Each change of product family takes time. Enumerate all 720 schedules and compare the best in each class of consecutive heavy jobs.

[![Production scheduling experiment at its default settings](preview.webp)](https://kimphuctran.github.io/book-labs/industry-5/)

With a penalty of six, the selected order is ADBECF. It has four units of summed tardiness and no back-to-back heavy jobs.

Find the smallest penalty that changes the preferred order. Compare its finishing time with its summed tardiness. These measure different costs.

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

Print ISBN 978-1-032-50620-3 · eBook ISBN 978-1-003-39932-2 · [DOI 10.1201/9781003399322](https://doi.org/10.1201/9781003399322)

The credited names apply to the book. This independent teaching example uses synthetic data. It does not reproduce the book text or report findings from its chapters.

[All companion labs](https://kimphuctran.github.io/book-labs/) · [Books and edited proceedings](https://sites.google.com/view/kim-phuc-tran#h.xxx9knt3r6xg)
