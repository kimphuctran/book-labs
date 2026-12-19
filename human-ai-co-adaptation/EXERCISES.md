# When the diagnostic assistant goes offline

A trainee sees one simulated pump fault per day. Each case has four possible diagnoses. A direct assistant displays its diagnosis immediately. A guided assistant asks for an initial diagnosis before showing a cue. The final assessment takes place without either assistant.

## Run the experiment

Use Python 3.9 or later and its standard library. Run these commands from the folder containing `lab.py`.

```sh
python lab.py --csv results.csv
python lab.py --decay 0
python lab.py --advice 0.55
python -m unittest -v
```

The CSV contains a row for each schedule. Accuracy values are probabilities between zero and one. The console displays the same values as percentages. To run a custom comparison from Python, call `from lab import simulate` and then `simulate(cases=30, gap=14)`.

## How the calculation works

Let $k$ be the chance that the trainee knows how to diagnose a randomly drawn case. Initially $k=0.32$. Without help, a trainee who does not know the mechanism guesses, so baseline accuracy is $0.25 + 0.75k = 0.49$.

On a practice day, the trainee attempts a diagnosis with probability $a$. The model sets $a=0.20$ for direct support and $a=0.85$ for guided support. If the trainee skips the attempt, they accept the AI answer, which has accuracy $q$. If they attempt an unfamiliar case, they turn to the AI with probability 0.45 and otherwise guess. Expected assisted accuracy is

$$
(1-a)q+a[k+(1-k)(0.45q+0.55/4)].
$$

Independent feedback after an attempt teaches an unfamiliar mechanism with probability $l$. A fraction $d$ of knowledge is lost overnight. The next morning's knowledge is

$$
k_{t+1}=[k_t+(1-k_t)la](1-d).
$$

The next-day column follows the final overnight update. The delayed test adds $g$ days without practice, leaving knowledge $k(1-d)^g$. On an unfamiliar machine, only a share $r$ of this knowledge applies. The remainder returns to chance-level guessing. The two test scores are calculated independently, so testing does not train the learner.

## Questions for a seminar

1. **Choose a success measure.** Under the defaults, direct support delivers 86.43% assisted accuracy against 84.69% for guidance. After the gap, the corresponding unaided scores are 54.10% and 76.54%. A plant must cover both routine shifts with AI and outages without AI. What fraction of outage cases would reverse the ranking under a weighted average of these two scores? What does that average omit?
2. **Control the dose.** Compare “Guided first” with “Guided last”. Both allocate 12 days to guidance. Set daily forgetting to zero, then increase it to 0.04. Explain why order affects delayed performance in one setting but leaves it unchanged in the other.
3. **Test a structural assumption.** Set advice accuracy to 0.55. Why does this affect only the assisted column? Sketch an alternative update in which wrong advice impairs learning. What data would let you distinguish that mechanism from forgetting?
4. **Separate retention from transfer.** Run `python lab.py --gap 14 --transfer 0`. Identify which outcome falls to chance. Propose a transfer assessment that changes the machine and preserves the fault mechanism.

## Limits

These deterministic expectations illustrate the consequences of chosen assumptions. The attempt rates, learning rates and transfer fractions are synthetic. The model omits anxiety, interaction time, selective use of advice, individual variation and differences in fault severity. It cannot establish the effectiveness of an intervention or diagnose an individual learner.
