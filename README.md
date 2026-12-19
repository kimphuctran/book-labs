# Books & companion labs

[Kim Phuc Tran](https://sites.google.com/view/kim-phuc-tran) · GEMTEX, ENSAIT, Université de Lille

[Explore the interactive catalogue](https://kimphuctran.github.io/book-labs/) · [Download all labs](https://github.com/kimphuctran/book-labs/archive/refs/heads/master.zip) · [Book references in BibTeX](books.bib)

How much is a second sensor reading worth? Which lots deserve a scarce inspection slot? What can a trainee do after the assistant goes away? Pick a question, change one setting and compare the consequences.

[![Interactive catalogue showing the two new Springer titles and the publication filters](catalogue.webp)](https://kimphuctran.github.io/book-labs/)

Each experiment pairs a standalone browser page with a Python model, tests and a short problem set. All examples use synthetic data. The numerical results describe these examples only. Links on the titles lead to the books.

## Published volumes

| Year | Book or proceedings | Experiment | Materials |
|---|---|---|---|
| 2026 | [Human-Centered Explainable Anomaly Detection for Smart Manufacturing in Industry 5.0](https://link.springer.com/book/10.1007/978-3-032-13657-2) | [Explainable monitoring](https://kimphuctran.github.io/book-labs/explainable-anomalies/) | [Python & exercises](explainable-anomalies/) |
| 2026 | [Responsible Artificial Intelligence and Data Science · RAIDS 2024](https://link.springer.com/book/10.1007/978-3-032-14055-5) | [Group calibration](https://kimphuctran.github.io/book-labs/raids-2024/) | [Python & exercises](raids-2024/) |
| 2025 | [Computational Techniques for Smart Manufacturing in Industry 5.0](https://www.routledge.com/Computational-Techniques-for-Smart-Manufacturing-in-Industry-50-Methods-and-Applications/Tran-He/p/book/9781032506203) | [Production scheduling](https://kimphuctran.github.io/book-labs/industry-5/) | [Python & exercises](industry-5/) |
| 2024 | [Artificial Intelligence for Safety and Reliability Engineering](https://link.springer.com/book/10.1007/978-3-031-71495-5) | [Common failures](https://kimphuctran.github.io/book-labs/safety-reliability/) | [Python & exercises](safety-reliability/) |
| 2024 | [The Seventh International Conference on Safety and Security with IoT · SaSeIoT 2023](https://link.springer.com/book/10.1007/978-3-031-53028-9) | [Sensor outages](https://kimphuctran.github.io/book-labs/saseiot-2023/) | [Python & exercises](saseiot-2023/) |
| 2023 | [Artificial Intelligence for Smart Manufacturing](https://link.springer.com/book/10.1007/978-3-031-30510-8) | [Inspection policy](https://kimphuctran.github.io/book-labs/smart-manufacturing/) | [Python & exercises](smart-manufacturing/) |
| 2022 | [Machine Learning and Probabilistic Graphical Models for Decision Support Systems](https://www.routledge.com/Machine-Learning-and-Probabilistic-Graphical-Models-for-Decision-Support/Tran/p/book/9781032039480) | [Bayesian evidence](https://kimphuctran.github.io/book-labs/graphical-models/) | [Python & exercises](graphical-models/) |
| 2022 | [Control Charts and Machine Learning for Anomaly Detection in Manufacturing](https://link.springer.com/book/10.1007/978-3-030-83819-5) | [Statistical process control](https://kimphuctran.github.io/book-labs/control-charts/) | [Python & exercises](control-charts/) |

## Forthcoming volumes

| Year | Book or proceedings | Experiment | Materials |
|---|---|---|---|
| 2027 | [Human–AI Co-Adaptation](https://link.springer.com/book/9783032494863) | [Assistance and retention](https://kimphuctran.github.io/book-labs/human-ai-co-adaptation/) | [Python & exercises](human-ai-co-adaptation/) |
| 2027 | [Reliable AI Systems](https://link.springer.com/book/9783032484055) | [Federated thermal prediction](https://kimphuctran.github.io/book-labs/reliable-ai-systems/) | [Python & exercises](reliable-ai-systems/) |
| 2027 | [Responsible Artificial Intelligence and Data Science · RAIDS 2026](https://link.springer.com/book/9783032471512) | [Expert review](https://kimphuctran.github.io/book-labs/raids-2026/) | [Python & exercises](raids-2026/) |

The year is the bibliographic year of the volume. The conference year appears in its short title. Springer released the first digital edition of *Control Charts and Machine Learning for Anomaly Detection in Manufacturing* in 2021 and lists the volume as © 2022.

## Use a lab

1. Open a lab and choose a measure. Pin a comparison and move a slider. Black marks show the previous values where row labels match.
2. Select **Export CSV** for the selected setting. Expand **Reproduce this setting in Python** to see how to generate the same table.
3. For an offline copy, extract the repository archive and open `index.html`. Each lab also works as a standalone HTML file.

From the repository root, try the example below with Python 3.10 or later. There are no package dependencies.

```sh
cd human-ai-co-adaptation
python lab.py --cases 24 --gap 7 --csv results.csv
python -m unittest -v
```

## How the pages work

The controls select precomputed results from each folder’s `lab.py`. There is no interpolation. The source models accept additional inputs through their command lines. To regenerate all eleven standalone experiments from the repository root, run `python tools/build.py`. The catalogue is a separate static page.

[Book metadata](books.json) records contributors in publication order and distinguishes the author of a monograph from the editors of a collection. The BibTeX entries cite the volumes. The teaching materials are independent examples. Publisher links lead to the original works.

[Academic website](https://sites.google.com/view/kim-phuc-tran#h.xxx9knt3r6xg) · [ORCID](https://orcid.org/0000-0002-6005-1497)
