# When is a second sensor worth buying?

A factory must inspect or release a unit after sensor A raises an alarm. Inspection costs 4 units and catches a defect with certainty. Releasing a defective unit costs 50. A good release costs zero. An optional second reading costs a fee regardless of its outcome.

Run `python lab.py --csv results.csv`. Every row describes one synthetic condition **after A has raised an alarm**. The two sensors have the same marginal sensitivity (90%) and false-positive rate (8%). B sometimes copies A. Otherwise it draws a fresh reading given the defect state. This creates the arrows D → A, D → B and A → B.

1. For a 2% defect rate, calculate the posterior probability after a single alarm. Show why the inspection threshold is 8%.
2. Compare the rows with 0% and 80% copying. For each outcome of B, identify the optimal action. Explain why a clear reading can stay equally persuasive while the expected value of buying B falls.
3. If a reading costs 0.50 units, which rows justify a purchase? At equality the two decisions have equal expected cost. Use the unrounded CSV for close calls.
4. Repeat with `python lab.py --prior 0.001`. Identify a decision that changes. At 100% copying the blank posterior represents an impossible outcome.

The **Max fee** column is the expected loss avoided per alarm before paying for B. To budget per incoming unit, multiply the net gain per alarm by the alarm probability. The model assumes known rates, immediate inspection and no production delay.
