# Books & companion labs

**English** · [Français](README.fr.md) · [Nederlands](README.nl.md) · [Tiếng Việt](README.vi.md)

[Kim Phuc Tran](https://sites.google.com/view/kim-phuc-tran) · GEMTEX, ENSAIT, Université de Lille

[Explore the interactive catalogue](https://kimphuctran.github.io/book-labs/) · [BibTeX references](books.bib) · [Book metadata](books.json)

[Automatic Control Theory · 25 Python labs and interactive stability tests](https://kimphuctran.github.io/automatic-control-theory/?lang=en) · [GitHub](https://github.com/kimphuctran/automatic-control-theory/blob/master/README.md)

What is a second sensor reading worth? Which lots deserve a scarce inspection slot? What can a trainee do after the assistant goes away? Choose a question and compare the results as you change the assumptions.

[![Interactive catalogue with two forthcoming Springer titles and filters for the seven published volumes](catalogue.webp)](https://kimphuctran.github.io/book-labs/)

Each of the nine book companions has its own GitHub repository. Open an experiment in your browser or follow the GitHub link to its Python model, exercises, tests and citation. The titles below lead to the publishers’ records.

## Published volumes

| Year | Book or proceedings | Experiment | Materials |
|---|---|---|---|
| 2026 | [Human-Centered Explainable Anomaly Detection for Smart Manufacturing in Industry 5.0](https://link.springer.com/book/10.1007/978-3-032-13657-2) | [Explainable monitoring](https://kimphuctran.github.io/explainable-anomaly-detection/) | [GitHub](https://github.com/kimphuctran/explainable-anomaly-detection) · [ZIP](https://github.com/kimphuctran/explainable-anomaly-detection/archive/refs/heads/master.zip) |
| 2025 | [Computational Techniques for Smart Manufacturing in Industry 5.0](https://www.routledge.com/Computational-Techniques-for-Smart-Manufacturing-in-Industry-50-Methods-and-Applications/Tran-He/p/book/9781032506203) | [Production scheduling](https://kimphuctran.github.io/computational-techniques-industry-5/) | [GitHub](https://github.com/kimphuctran/computational-techniques-industry-5) · [ZIP](https://github.com/kimphuctran/computational-techniques-industry-5/archive/refs/heads/master.zip) |
| 2024 | [Artificial Intelligence for Safety and Reliability Engineering](https://link.springer.com/book/10.1007/978-3-031-71495-5) | [Common failures](https://kimphuctran.github.io/ai-safety-reliability/) | [GitHub](https://github.com/kimphuctran/ai-safety-reliability) · [ZIP](https://github.com/kimphuctran/ai-safety-reliability/archive/refs/heads/master.zip) |
| 2024 | [The Seventh International Conference on Safety and Security with IoT · SaSeIoT 2023](https://link.springer.com/book/10.1007/978-3-031-53028-9) | [Sensor outages](https://kimphuctran.github.io/saseiot-2023/) | [GitHub](https://github.com/kimphuctran/saseiot-2023) · [ZIP](https://github.com/kimphuctran/saseiot-2023/archive/refs/heads/master.zip) |
| 2023 | [Artificial Intelligence for Smart Manufacturing](https://link.springer.com/book/10.1007/978-3-031-30510-8) | [Inspection policy](https://kimphuctran.github.io/ai-smart-manufacturing/) | [GitHub](https://github.com/kimphuctran/ai-smart-manufacturing) · [ZIP](https://github.com/kimphuctran/ai-smart-manufacturing/archive/refs/heads/master.zip) |
| 2022 | [Machine Learning and Probabilistic Graphical Models for Decision Support Systems](https://www.routledge.com/Machine-Learning-and-Probabilistic-Graphical-Models-for-Decision-Support/Tran/p/book/9781032039480) | [Bayesian evidence](https://kimphuctran.github.io/graphical-models-decision-support/) | [GitHub](https://github.com/kimphuctran/graphical-models-decision-support) · [ZIP](https://github.com/kimphuctran/graphical-models-decision-support/archive/refs/heads/master.zip) |
| 2022 | [Control Charts and Machine Learning for Anomaly Detection in Manufacturing](https://link.springer.com/book/10.1007/978-3-030-83819-5) | [Statistical process control](https://kimphuctran.github.io/control-charts-machine-learning/) | [GitHub](https://github.com/kimphuctran/control-charts-machine-learning) · [ZIP](https://github.com/kimphuctran/control-charts-machine-learning/archive/refs/heads/master.zip) |

## Forthcoming volumes

| Year | Book or proceedings | Experiment | Materials |
|---|---|---|---|
| 2027 | [Human–AI Co-Adaptation](https://link.springer.com/book/9783032494863) | [Assistance and retention](https://kimphuctran.github.io/human-ai-co-adaptation/) | [GitHub](https://github.com/kimphuctran/human-ai-co-adaptation) · [ZIP](https://github.com/kimphuctran/human-ai-co-adaptation/archive/refs/heads/master.zip) |
| 2027 | [Reliable AI Systems](https://link.springer.com/book/9783032484055) | [Federated thermal prediction](https://kimphuctran.github.io/reliable-ai-systems/) | [GitHub](https://github.com/kimphuctran/reliable-ai-systems) · [ZIP](https://github.com/kimphuctran/reliable-ai-systems/archive/refs/heads/master.zip) |

The year refers to the volume. Springer released the first digital edition of *Control Charts and Machine Learning for Anomaly Detection in Manufacturing* in 2021 and lists the volume as © 2022.

## Run an experiment

1. Open a lab and choose a measure. Pin a comparison and move a slider. Black marks show the previous values where row labels match.
2. Select **Export CSV** for the selected setting. Expand **Reproduce this setting in Python** to see how to generate the same table.
3. To work offline, download the ZIP for that book, extract it and open `index.html`.

For example, to run the learning experiment with Python 3.10 or later, use the commands below. The model uses only the standard library.

```sh
git clone https://github.com/kimphuctran/human-ai-co-adaptation.git
cd human-ai-co-adaptation
python lab.py --cases 24 --gap 7 --csv results.csv
python -m unittest -v
```

All examples use synthetic data. The numerical results describe these examples only. Each book’s repository contains everything needed to run its lab. This directory also preserves earlier links to those labs.

[Books and edited proceedings](https://sites.google.com/view/kim-phuc-tran#h.xxx9knt3r6xg) · [ORCID](https://orcid.org/0000-0002-6005-1497)
