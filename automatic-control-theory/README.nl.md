# Automatische regeltechniek

[English](README.md) · [Français](README.fr.md) · **Nederlands** · [Tiếng Việt](README.vi.md)

**Kim Phuc Tran** · [ENSAIT, Université de Lille](https://sites.google.com/view/kim-phuc-tran)  
*Automatic Control Theory. From feedback fundamentals to AI-enabled systems* · 2026

[Naar de practica](https://kimphuctran.github.io/book-labs/automatic-control-theory/?lang=nl) · [Stabiliteitssimulator](https://kimphuctran.github.io/book-labs/automatic-control-theory/stability.html?lang=nl) · [Download de practica](https://kimphuctran.github.io/book-labs/automatic-control-theory/Python_Labs.zip)

Voorspel de uitkomst, voer het experiment uit en verander één aanname. Maak in je verslag onderscheid tussen een bewijs, een numerieke controle en een waarneming.

## Experimenten met Python

Gebruik Python 3.12. Pak het archief uit en open een terminal in de map met het bestand requirements.txt. Maak een virtuele omgeving aan en activeer die. Voer de volgende opdrachten uit.

~~~sh
python -m pip install -r requirements.txt
python labs/lab01.py
python run_all.py
~~~

Elk script slaat een pdf op in de map figures. Installeer en start JupyterLab met de laatste twee opdrachten in dezelfde omgeving om de notebooks te openen. De gegevens zijn gesimuleerd. De programma’s sturen geen echte actuatoren aan.

~~~sh
python -m pip install jupyterlab
python -m jupyterlab
~~~

| # | Vraag | Code | Notebook |
|---|---|---|---|
| 01 | **Temperatuurregeling** · Hoeveel verschuift elke evenwichtstemperatuur als het warmteverlies met 4 W toeneemt? | [Python](labs/lab01.py) | [Jupyter](notebooks/notebook01.ipynb) |
| 02 | **Terugkoppeling** · Welk testsignaal onthult een verkeerd teken voor de meetruis in de uitgangsvergelijking? | [Python](labs/lab02.py) | [Jupyter](notebooks/notebook02.ipynb) |
| 03 | **Nulpunten en doorschot** · Hoe verandert de beginbeweging als het nulpunt van −4 naar +4 verschuift? | [Python](labs/lab03.py) | [Jupyter](notebooks/notebook03.ipynb) |
| 04 | **Wortellijn** · Hoeveel polen gaan naar het rechterhalfvlak als K van 5,9 naar 6,1 stijgt? | [Python](labs/lab04.py) | [Jupyter](notebooks/notebook04.ipynb) |
| 05 | **Nyquist en vertraging** · Bij welke vertraging verdwijnt de fasemarge op de frequentie waar de versterking 0 dB is? | [Python](labs/lab05.py) | [Jupyter](notebooks/notebook05.ipynb) |
| 06 | **Integratorverzadiging** · Waarom blijft de gewone PI-regelaar na de verlaging van de gewenste temperatuur op 12 s vol vermogen vragen? | [Python](labs/lab06.py) | [Jupyter](notebooks/notebook06.ipynb) |
| 07 | **Poolplaatsing** · Hoe verandert de piekkracht als de polen van −3 en −2 naar −6 en −4 verschuiven? | [Python](labs/lab07.py) | [Jupyter](notebooks/notebook07.ipynb) |
| 08 | **Bemonstering en stabiliteit** · Waarom gedraagt de slede zich anders bij bemonsteringsperioden van 0,35 s en 0,45 s? | [Python](labs/lab08.py) | [Jupyter](notebooks/notebook08.ipynb) |
| 09 | **Snelheidsschatting** · Hoeveel lager is de RMSE van de geschatte snelheid met het Kalmanfilter dan met achterwaartse verschillen? | [Python](labs/lab09.py) | [Jupyter](notebooks/notebook09.ipynb) |
| 10 | **Lokale Lyapunovanalyse** · Welke grens voor de afname van de Lyapunovfunctie volgt uit matrix P bij een straal van 1,5? | [Python](labs/lab10.py) | [Jupyter](notebooks/notebook10.ipynb) |
| 11 | **Optimale terugkoppeling** · Hoe dicht ligt de laagste kost op het rooster van versterkingen bij de Riccati-oplossing? | [Python](labs/lab11.py) | [Jupyter](notebooks/notebook11.ipynb) |
| 12 | **Voorspellende regeling met beperkingen** · Waarom zijn de vier ingangen van het eerste optimale plan allemaal −1 bij begintoestand 3? | [Python](labs/lab12.py) | [Jupyter](notebooks/notebook12.ipynb) |
| 13 | **Digitale temperatuurregeling** · Bij welke versterking bereikt de discrete pool −1 als de bemonsteringsperiode 1 s is? | [Python](labs/lab13.py) | [Jupyter](notebooks/notebook13.ipynb) |
| 14 | **Frequentieroosters** · Is 0,45 s langer dan de eerste kritieke vertraging die uit de fasemarge volgt? | [Python](labs/lab14.py) | [Jupyter](notebooks/notebook14.ipynb) |
| 15 | **MPC met CVXPY** · Waarom is een plan met vier stappen wel haalbaar vanuit toestand 3 maar niet vanuit 3,5? | [Python](labs/lab15.py) | [Jupyter](notebooks/notebook15.ipynb) |
| 16 | **Systeemidentificatie** · Hoe veranderen de rang van de datamatrix en de validatiefout als de amplitude van de excitatie van 0 naar 0,3 gaat? | [Python](labs/lab16.py) | [Jupyter](notebooks/notebook16.ipynb) |
| 17 | **Neurale terugkoppeling** · Hoe verandert de lokale pool als de Lipschitzconstante van de correctie hoogstens 0,35 mag zijn? | [Python](labs/lab17.py) | [Jupyter](notebooks/notebook17.ipynb) |
| 18 | **Beleidsiteratie** · Hoe dicht ligt de geleerde versterking na zes updates bij de LQR-versterking als de beginwaarde 0,3 is? | [Python](labs/lab18.py) | [Jupyter](notebooks/notebook18.ipynb) |
| 19 | **Geschakelde systemen** · Hoe verandert de spectrale straal van het tweestapsproduct als het element naast de diagonaal van 0,4 naar 0,8 stijgt? | [Python](labs/lab19.py) | [Jupyter](notebooks/notebook19.ipynb) |
| 20 | **Stuursignalen filteren** · Welke invloed heeft een contractiefactor van 0,8 op de absolute eindtoestand bij verstoringen met een grootte van hoogstens 0,08? | [Python](labs/lab20.py) | [Jupyter](notebooks/notebook20.ipynb) |
| 21 | **Wrijving in een robotgewricht** · Waarom neemt de energie van het gewricht toe als de geschatte wrijving zonder begrenzing wordt gecompenseerd? | [Python](labs/lab21.py) | [Jupyter](notebooks/notebook21.ipynb) |
| 22 | **Productieplanning** · Hoe verandert de foutnorm als elke planningsmodus drie perioden behouden blijft? | [Python](labs/lab22.py) | [Jupyter](notebooks/notebook22.ipynb) |
| 23 | **Trajectvolging van een voertuig** · Hoe verandert de spectrale straal bij 3 m per meetinterval als het camerabeeld één interval vertraagd is? | [Python](labs/lab23.py) | [Jupyter](notebooks/notebook23.ipynb) |
| 24 | **Evenwicht van een mensachtige robot** · Waarom leiden beginuitwijkingen van 0,20 m en 0,21 m bij een maximaal stapbereik van 0,30 m tot verschillende uitkomsten? | [Python](labs/lab24.py) | [Jupyter](notebooks/notebook24.ipynb) |
| 25 | **Voorraadaanvulling** · Hoe verandert de variantie van de bestellingen als het geschatte model de nulvoorspelling vervangt? | [Python](labs/lab25.py) | [Jupyter](notebooks/notebook25.ipynb) |
