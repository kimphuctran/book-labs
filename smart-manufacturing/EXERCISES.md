# Which lots should the team inspect?

A quality classifier scores nine synthetic lots. Three slots remain before dispatch. The cost of releasing a defective lot depends on its destination, and inspections differ in cost.

## Run the experiment

Use Python 3.10 or later in this directory.

```sh
python lab.py --capacity 3 --csv results.csv
python lab.py --capacity 9
python lab.py --risk-factor 0.1
python -m unittest -v
```

The `LOTS` table in `lab.py` supplies the model probability, loss on a defective release and all-in containment cost. Each inspection occupies one slot and catches any defect in that lot. Releasing a lot with risk p and loss L costs p × L in expectation. Inspection costs c. The expected saving is p × L − c.

| Policy | Allocation |
|---|---|
| release | Inspect nothing |
| risk | Fill the available slots in order of decreasing defect probability |
| value | Inspect up to the slot limit in order of decreasing positive expected saving |

## Investigate

1. For three slots, calculate the savings for lots B and G. Why does the value rule choose G even though B has much higher risk?
2. The risk rule leaves 0.80 expected escapes at cost 427.00, while the value rule leaves 2.13 at cost 200.78. Choose a rule for a manager who wants at most one expected escape. Explain what an expectation can guarantee about a single batch.
3. Compare capacities from zero to nine. Find the first extra slot the value rule leaves unused. Prove the rule minimises fitted expected cost by considering the effect of exchanging one selected and one unselected lot.
4. The risk factor multiplies probabilities only at evaluation, with values capped at one. Find a factor at which releasing every lot costs less than following the original value rule. Explain why the original ranking can be wrong under miscalibration.

All costs are synthetic, in common arbitrary units. Real constraints such as unequal inspection times, imperfect detection and mandatory checks can make this ranking inappropriate.
