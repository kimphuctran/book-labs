# Boeken en practica

[English](README.md) · [Français](README.fr.md) · **Nederlands** · [Tiếng Việt](README.vi.md)

[Kim Phuc Tran](https://sites.google.com/view/kim-phuc-tran) · GEMTEX, ENSAIT, Université de Lille

[Interactieve catalogus](https://kimphuctran.github.io/book-labs/?lang=nl) · [BibTeX-verwijzingen](books.bib) · [Boekgegevens](books.json)

[Automatische regeltechniek · 25 Pythonpractica en interactieve stabiliteitstoetsen](https://kimphuctran.github.io/automatic-control-theory/?lang=nl) · [GitHub](https://github.com/kimphuctran/automatic-control-theory/blob/master/README.nl.md)

Wat is een tweede sensormeting waard? Welke partijen verdienen de laatste inspectieplaatsen? Wat kan een cursist nog nadat de assistent wegvalt? Kies een vraag, verander de aannames en vergelijk de uitkomsten.

[![Interactieve catalogus met twee aangekondigde Springer-titels en filters voor de zeven verschenen boeken](catalogue.webp)](https://kimphuctran.github.io/book-labs/?lang=nl)

Elk van de negen practica heeft een eigen GitHub-repository. Open een experiment in je browser of bekijk op GitHub het Pythonmodel, de oefeningen, de tests en de bronvermelding. De boektitels leiden naar de pagina’s van de uitgevers.

## Verschenen boeken

| Jaar | Boek of conferentiebundel | Experiment | Materiaal |
|---|---|---|---|
| 2026 | [Human-Centered Explainable Anomaly Detection for Smart Manufacturing in Industry 5.0](https://link.springer.com/book/10.1007/978-3-032-13657-2) | [Uitlegbare bewaking](https://kimphuctran.github.io/explainable-anomaly-detection/?lang=nl) | [GitHub](https://github.com/kimphuctran/explainable-anomaly-detection) · [ZIP](https://github.com/kimphuctran/explainable-anomaly-detection/archive/refs/heads/master.zip) |
| 2025 | [Computational Techniques for Smart Manufacturing in Industry 5.0](https://www.routledge.com/Computational-Techniques-for-Smart-Manufacturing-in-Industry-50-Methods-and-Applications/Tran-He/p/book/9781032506203) | [Productieplanning](https://kimphuctran.github.io/computational-techniques-industry-5/?lang=nl) | [GitHub](https://github.com/kimphuctran/computational-techniques-industry-5) · [ZIP](https://github.com/kimphuctran/computational-techniques-industry-5/archive/refs/heads/master.zip) |
| 2024 | [Artificial Intelligence for Safety and Reliability Engineering](https://link.springer.com/book/10.1007/978-3-031-71495-5) | [Storingen met een gemeenschappelijke oorzaak](https://kimphuctran.github.io/ai-safety-reliability/?lang=nl) | [GitHub](https://github.com/kimphuctran/ai-safety-reliability) · [ZIP](https://github.com/kimphuctran/ai-safety-reliability/archive/refs/heads/master.zip) |
| 2024 | [The Seventh International Conference on Safety and Security with IoT · SaSeIoT 2023](https://link.springer.com/book/10.1007/978-3-031-53028-9) | [Uitval van sensorsignalen](https://kimphuctran.github.io/saseiot-2023/?lang=nl) | [GitHub](https://github.com/kimphuctran/saseiot-2023) · [ZIP](https://github.com/kimphuctran/saseiot-2023/archive/refs/heads/master.zip) |
| 2023 | [Artificial Intelligence for Smart Manufacturing](https://link.springer.com/book/10.1007/978-3-031-30510-8) | [Inspectiebeleid](https://kimphuctran.github.io/ai-smart-manufacturing/?lang=nl) | [GitHub](https://github.com/kimphuctran/ai-smart-manufacturing) · [ZIP](https://github.com/kimphuctran/ai-smart-manufacturing/archive/refs/heads/master.zip) |
| 2022 | [Machine Learning and Probabilistic Graphical Models for Decision Support Systems](https://www.routledge.com/Machine-Learning-and-Probabilistic-Graphical-Models-for-Decision-Support/Tran/p/book/9781032039480) | [Bayesiaanse bewijskracht](https://kimphuctran.github.io/graphical-models-decision-support/?lang=nl) | [GitHub](https://github.com/kimphuctran/graphical-models-decision-support) · [ZIP](https://github.com/kimphuctran/graphical-models-decision-support/archive/refs/heads/master.zip) |
| 2022 | [Control Charts and Machine Learning for Anomaly Detection in Manufacturing](https://link.springer.com/book/10.1007/978-3-030-83819-5) | [Statistische procesbeheersing](https://kimphuctran.github.io/control-charts-machine-learning/?lang=nl) | [GitHub](https://github.com/kimphuctran/control-charts-machine-learning) · [ZIP](https://github.com/kimphuctran/control-charts-machine-learning/archive/refs/heads/master.zip) |

## Te verschijnen boeken

| Jaar | Boek of conferentiebundel | Experiment | Materiaal |
|---|---|---|---|
| 2027 | [Human–AI Co-Adaptation](https://link.springer.com/book/9783032494863) | [Ondersteuning en kennisbehoud](https://kimphuctran.github.io/human-ai-co-adaptation/?lang=nl) | [GitHub](https://github.com/kimphuctran/human-ai-co-adaptation) · [ZIP](https://github.com/kimphuctran/human-ai-co-adaptation/archive/refs/heads/master.zip) |
| 2027 | [Reliable AI Systems](https://link.springer.com/book/9783032484055) | [Gefedereerde temperatuurvoorspelling](https://kimphuctran.github.io/reliable-ai-systems/?lang=nl) | [GitHub](https://github.com/kimphuctran/reliable-ai-systems) · [ZIP](https://github.com/kimphuctran/reliable-ai-systems/archive/refs/heads/master.zip) |

Het jaartal verwijst naar de betreffende uitgave. Springer bracht de eerste digitale editie van *Control Charts and Machine Learning for Anomaly Detection in Manufacturing* in 2021 uit en vermeldt © 2022 voor het boek.

## Een experiment uitvoeren

1. Open een practicum en kies een maatstaf. Kies **Vergelijking vastzetten** en verplaats een schuifregelaar. Zwarte streepjes tonen de vorige waarden voor rijen met dezelfde naam.
2. Kies **CSV exporteren** voor de huidige instellingen. Onder **Deze instellingen in Python reproduceren** vind je de opdracht om dezelfde tabel te maken.
3. Wil je offline werken? Download het ZIP-bestand van het boek, pak het uit en open `index.html`.

Met de volgende opdrachten voer je het leerexperiment uit met Python 3.10 of hoger. Het model gebruikt alleen de standaardbibliotheek.

```sh
git clone https://github.com/kimphuctran/human-ai-co-adaptation.git
cd human-ai-co-adaptation
python lab.py --cases 24 --gap 7 --csv results.csv
python -m unittest -v
```

Alle voorbeelden gebruiken gesimuleerde gegevens. De getallen gelden uitsluitend voor deze voorbeelden. De repository van elk boek bevat alles wat je voor het bijbehorende practicum nodig hebt. Ook oudere links naar de practica blijven via deze catalogus beschikbaar.

[Boeken en conferentiebundels](https://sites.google.com/view/kim-phuc-tran#h.xxx9knt3r6xg) · [ORCID](https://orcid.org/0000-0002-6005-1497)
