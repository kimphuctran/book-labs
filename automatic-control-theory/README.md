# Automatic Control Theory

**English** · [Français](README.fr.md) · [Nederlands](README.nl.md) · [Tiếng Việt](README.vi.md)

**Kim Phuc Tran** · [ENSAIT, Université de Lille](https://sites.google.com/view/kim-phuc-tran)  
*Automatic Control Theory. From feedback fundamentals to AI-enabled systems* · 2026

[Explore the lab](https://kimphuctran.github.io/book-labs/automatic-control-theory/?lang=en) · [Stability simulator](https://kimphuctran.github.io/book-labs/automatic-control-theory/stability.html?lang=en) · [Download the labs](https://kimphuctran.github.io/book-labs/automatic-control-theory/Python_Labs.zip)

Predict a result, run the experiment and change one assumption. In your report distinguish a proof, a numerical check and an observation.

## Python experiments

Use Python 3.12. Extract the archive and open a terminal beside the requirements file. Create a virtual environment and activate it. Run the following commands.

~~~sh
python -m pip install -r requirements.txt
python labs/lab01.py
python run_all.py
~~~

Each script saves a PDF in the figures folder. To open notebooks, install JupyterLab with the last two commands below in the same environment. All data are synthetic. These exercises have no connection to real actuators.

~~~sh
python -m pip install jupyterlab
python -m jupyterlab
~~~

| # | Question | Code | Notebook |
|---|---|---|---|
| 01 | **Thermal feedback** · When heat loss increases by 4 W, how far does each equilibrium shift? | [Python](labs/lab01.py) | [Jupyter](notebooks/notebook01.ipynb) |
| 02 | **Feedback paths** · Which test input detects a reversed sensor-noise sign in the output equation? | [Python](labs/lab02.py) | [Jupyter](notebooks/notebook02.ipynb) |
| 03 | **Zeros and overshoot** · How does moving the zero from −4 to +4 change the initial motion? | [Python](labs/lab03.py) | [Jupyter](notebooks/notebook03.ipynb) |
| 04 | **Root locus** · How many poles cross into the right half-plane as K increases from 5.9 to 6.1? | [Python](labs/lab04.py) | [Jupyter](notebooks/notebook04.ipynb) |
| 05 | **Nyquist and delay** · What delay consumes the entire phase margin at the gain crossover? | [Python](labs/lab05.py) | [Jupyter](notebooks/notebook05.ipynb) |
| 06 | **Integrator windup** · Why does ordinary PI control still request full power after the target drops at 12 s? | [Python](labs/lab06.py) | [Jupyter](notebooks/notebook06.ipynb) |
| 07 | **Pole placement** · What happens to peak force when the poles move from −3 and −2 to −6 and −4? | [Python](labs/lab07.py) | [Jupyter](notebooks/notebook07.ipynb) |
| 08 | **Sampling and stability** · Why does the sampled stage behave differently at periods of 0.35 s and 0.45 s? | [Python](labs/lab08.py) | [Jupyter](notebooks/notebook08.ipynb) |
| 09 | **Velocity estimation** · How much does the Kalman filter reduce velocity RMSE relative to backward differences? | [Python](labs/lab09.py) | [Jupyter](notebooks/notebook09.ipynb) |
| 10 | **Local Lyapunov analysis** · At radius 1.5, what bound on the decay of the Lyapunov function follows from the matrix P? | [Python](labs/lab10.py) | [Jupyter](notebooks/notebook10.ipynb) |
| 11 | **Optimal feedback** · How close is the minimum cost on the gain grid to the Riccati solution? | [Python](labs/lab11.py) | [Jupyter](notebooks/notebook11.ipynb) |
| 12 | **Constrained MPC** · Starting at state 3, why are all four inputs in the first optimal plan equal to −1? | [Python](labs/lab12.py) | [Jupyter](notebooks/notebook12.ipynb) |
| 13 | **Digital thermal control** · At a sample period of 1 s, which gain makes the digital pole reach −1? | [Python](labs/lab13.py) | [Jupyter](notebooks/notebook13.ipynb) |
| 14 | **Frequency grids** · Does a delay of 0.45 s exceed the first critical delay calculated from the phase margin? | [Python](labs/lab14.py) | [Jupyter](notebooks/notebook14.ipynb) |
| 15 | **MPC with CVXPY** · Why is a four-step plan feasible from 3 but infeasible from 3.5? | [Python](labs/lab15.py) | [Jupyter](notebooks/notebook15.ipynb) |
| 16 | **System identification** · How does changing the probe amplitude from 0 to 0.3 affect the data rank and validation error? | [Python](labs/lab16.py) | [Jupyter](notebooks/notebook16.ipynb) |
| 17 | **Neural feedback** · How does limiting the correction’s Lipschitz bound to 0.35 change the local pole? | [Python](labs/lab17.py) | [Jupyter](notebooks/notebook17.ipynb) |
| 18 | **Policy iteration** · Starting at gain 0.3, how close is the learned gain to the LQR gain after six updates? | [Python](labs/lab18.py) | [Jupyter](notebooks/notebook18.ipynb) |
| 19 | **Switched systems** · How does increasing the off-diagonal entry from 0.4 to 0.8 change the two-step spectral radius? | [Python](labs/lab19.py) | [Jupyter](notebooks/notebook19.ipynb) |
| 20 | **Action filtering** · With disturbances bounded by 0.08, how does a contraction factor of 0.8 affect the final state magnitude? | [Python](labs/lab20.py) | [Jupyter](notebooks/notebook20.ipynb) |
| 21 | **Robot joint friction** · Why does applying the fitted friction compensation without a limit increase joint energy? | [Python](labs/lab21.py) | [Jupyter](notebooks/notebook21.ipynb) |
| 22 | **Factory dispatch** · What happens to the error norm when each dispatch mode is held for three periods? | [Python](labs/lab22.py) | [Jupyter](notebooks/notebook22.ipynb) |
| 23 | **Vehicle path tracking** · At 3 m per sample, how does a one-sample image delay change the spectral radius? | [Python](labs/lab23.py) | [Jupyter](notebooks/notebook23.ipynb) |
| 24 | **Humanoid balance** · With a reach of 0.30 m, why do initial offsets of 0.20 m and 0.21 m lead to different outcomes? | [Python](labs/lab24.py) | [Jupyter](notebooks/notebook24.ipynb) |
| 25 | **Supply chain replenishment** · How does using the fitted demand forecast instead of a zero forecast change order variance? | [Python](labs/lab25.py) | [Jupyter](notebooks/notebook25.ipynb) |
