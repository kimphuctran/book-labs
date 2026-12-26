# Livres et ateliers pratiques

[English](README.md) · **Français** · [Nederlands](README.nl.md) · [Tiếng Việt](README.vi.md)

[Kim Phuc Tran](https://sites.google.com/view/kim-phuc-tran) · GEMTEX, ENSAIT, Université de Lille

[Explorer le catalogue interactif](https://kimphuctran.github.io/book-labs/?lang=fr) · [Références BibTeX](books.bib) · [Métadonnées des ouvrages](books.json)

[Théorie de la commande automatique · 25 TP Python et tests de stabilité interactifs](https://kimphuctran.github.io/automatic-control-theory/?lang=fr) · [GitHub](https://github.com/kimphuctran/automatic-control-theory/blob/master/README.fr.md)

Quelle valeur a la mesure d’un deuxième capteur ? Quels lots contrôler en priorité lorsque les créneaux sont rares ? Que sait encore faire une personne en formation quand l’assistant se retire ? Choisissez une question, modifiez les hypothèses et comparez les résultats.

[![Catalogue interactif des deux ouvrages à paraître chez Springer et des sept volumes déjà publiés](catalogue.webp)](https://kimphuctran.github.io/book-labs/?lang=fr)

Chacun des neuf ateliers possède son propre dépôt GitHub. Lancez une expérience dans votre navigateur ou consultez le modèle Python, les exercices, les tests et la référence bibliographique sur GitHub. Les titres renvoient aux fiches des éditeurs.

## Ouvrages parus

| Année | Livre ou actes de conférence | Expérience | Ressources |
|---|---|---|---|
| 2026 | [Human-Centered Explainable Anomaly Detection for Smart Manufacturing in Industry 5.0](https://link.springer.com/book/10.1007/978-3-032-13657-2) | [Surveillance explicable](https://kimphuctran.github.io/explainable-anomaly-detection/?lang=fr) | [GitHub](https://github.com/kimphuctran/explainable-anomaly-detection) · [ZIP](https://github.com/kimphuctran/explainable-anomaly-detection/archive/refs/heads/master.zip) |
| 2025 | [Computational Techniques for Smart Manufacturing in Industry 5.0](https://www.routledge.com/Computational-Techniques-for-Smart-Manufacturing-in-Industry-50-Methods-and-Applications/Tran-He/p/book/9781032506203) | [Ordonnancement de la production](https://kimphuctran.github.io/computational-techniques-industry-5/?lang=fr) | [GitHub](https://github.com/kimphuctran/computational-techniques-industry-5) · [ZIP](https://github.com/kimphuctran/computational-techniques-industry-5/archive/refs/heads/master.zip) |
| 2024 | [Artificial Intelligence for Safety and Reliability Engineering](https://link.springer.com/book/10.1007/978-3-031-71495-5) | [Défaillances de cause commune](https://kimphuctran.github.io/ai-safety-reliability/?lang=fr) | [GitHub](https://github.com/kimphuctran/ai-safety-reliability) · [ZIP](https://github.com/kimphuctran/ai-safety-reliability/archive/refs/heads/master.zip) |
| 2024 | [The Seventh International Conference on Safety and Security with IoT · SaSeIoT 2023](https://link.springer.com/book/10.1007/978-3-031-53028-9) | [Interruptions des transmissions](https://kimphuctran.github.io/saseiot-2023/?lang=fr) | [GitHub](https://github.com/kimphuctran/saseiot-2023) · [ZIP](https://github.com/kimphuctran/saseiot-2023/archive/refs/heads/master.zip) |
| 2023 | [Artificial Intelligence for Smart Manufacturing](https://link.springer.com/book/10.1007/978-3-031-30510-8) | [Politique de contrôle](https://kimphuctran.github.io/ai-smart-manufacturing/?lang=fr) | [GitHub](https://github.com/kimphuctran/ai-smart-manufacturing) · [ZIP](https://github.com/kimphuctran/ai-smart-manufacturing/archive/refs/heads/master.zip) |
| 2022 | [Machine Learning and Probabilistic Graphical Models for Decision Support Systems](https://www.routledge.com/Machine-Learning-and-Probabilistic-Graphical-Models-for-Decision-Support/Tran/p/book/9781032039480) | [Inférence bayésienne](https://kimphuctran.github.io/graphical-models-decision-support/?lang=fr) | [GitHub](https://github.com/kimphuctran/graphical-models-decision-support) · [ZIP](https://github.com/kimphuctran/graphical-models-decision-support/archive/refs/heads/master.zip) |
| 2022 | [Control Charts and Machine Learning for Anomaly Detection in Manufacturing](https://link.springer.com/book/10.1007/978-3-030-83819-5) | [Maîtrise statistique des procédés](https://kimphuctran.github.io/control-charts-machine-learning/?lang=fr) | [GitHub](https://github.com/kimphuctran/control-charts-machine-learning) · [ZIP](https://github.com/kimphuctran/control-charts-machine-learning/archive/refs/heads/master.zip) |

## Ouvrages à paraître

| Année | Livre ou actes de conférence | Expérience | Ressources |
|---|---|---|---|
| 2027 | [Human–AI Co-Adaptation](https://link.springer.com/book/9783032494863) | [Assistance et mémorisation](https://kimphuctran.github.io/human-ai-co-adaptation/?lang=fr) | [GitHub](https://github.com/kimphuctran/human-ai-co-adaptation) · [ZIP](https://github.com/kimphuctran/human-ai-co-adaptation/archive/refs/heads/master.zip) |
| 2027 | [Reliable AI Systems](https://link.springer.com/book/9783032484055) | [Prévision thermique fédérée](https://kimphuctran.github.io/reliable-ai-systems/?lang=fr) | [GitHub](https://github.com/kimphuctran/reliable-ai-systems) · [ZIP](https://github.com/kimphuctran/reliable-ai-systems/archive/refs/heads/master.zip) |

L’année indiquée est celle du volume. Pour *Control Charts and Machine Learning for Anomaly Detection in Manufacturing*, Springer a publié la première édition numérique en 2021 et indique © 2022 pour le volume.

## Réaliser une expérience

1. Ouvrez un atelier et choisissez un indicateur. Sélectionnez **Fixer la référence** et déplacez un curseur. Les traits noirs indiquent les valeurs précédentes des lignes portant le même libellé.
2. Choisissez **Exporter en CSV** pour enregistrer les résultats de cette configuration. Ouvrez **Reproduire cette configuration en Python** pour obtenir la commande qui produit le même tableau.
3. Pour travailler hors ligne, téléchargez le fichier ZIP de l’ouvrage, décompressez-le et ouvrez `index.html`.

Pour lancer l’expérience sur l’apprentissage avec Python 3.10 ou une version ultérieure, exécutez les commandes ci-dessous. Le modèle utilise uniquement la bibliothèque standard.

```sh
git clone https://github.com/kimphuctran/human-ai-co-adaptation.git
cd human-ai-co-adaptation
python lab.py --cases 24 --gap 7 --csv results.csv
python -m unittest -v
```

Tous les exemples utilisent des données simulées. Les résultats numériques se rapportent uniquement aux exemples présentés. Chaque dépôt contient les fichiers nécessaires à son atelier. Ce catalogue conserve également les anciens liens vers ces ateliers.

[Livres et actes de conférences](https://sites.google.com/view/kim-phuc-tran#h.xxx9knt3r6xg) · [ORCID](https://orcid.org/0000-0002-6005-1497)
