# Planning a shift with competing priorities

One team must process six jobs. A family change requires setup time. Three jobs need heavy handling, and the team wants to avoid scheduling these back to back.

## Run the experiment

Use Python 3.10 or later in this directory.

```sh
python lab.py --penalty 6 --csv results.csv
python lab.py --penalty 0
python lab.py --penalty 2 --setup 2
python -m unittest -v
```

Each job is available at time zero. Processing times and due dates are measured in ten-minute units. See `JOBS` in `lab.py` for the six records. A setup precedes every change of family. A setup still leaves the two jobs adjacent for counting consecutive heavy pairs. Three heavy jobs in sequence contribute two pairs.

For each schedule, sum `max(0, completion − due)` over all jobs. Add the penalty multiplied by the number of consecutive heavy pairs. The program enumerates all 720 schedules and keeps the least tardy schedule for each pair count. It breaks within-count ties by earlier finish and then alphabetical order. Equal overall objectives favour fewer heavy pairs.

## Investigate

1. Trace the completion times for ABCDEF and ADBECF at the default setup. Which jobs contribute the four units of total tardiness in ADBECF? Why can a schedule ending earlier have greater total tardiness?
2. The best total tardiness is 0, 1 or 4 for two, one or zero heavy pairs respectively. Derive the two penalty values where the preferred pair count changes. Test the ties and one point on each side.
3. Double the setup time and identify any schedule that another returned schedule beats on both objectives. Compare a hard rule forbidding consecutive heavy jobs to a penalty that permits exceptions.

The penalty expresses a negotiable planning preference. The count of heavy pairs is a teaching proxy without a validated relationship to fatigue or injury. The enumeration assumes one machine, no interruptions and fixed processing times. Its factorial cost limits the method to small sets.
