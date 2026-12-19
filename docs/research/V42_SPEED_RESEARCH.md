# Wits Soccer Agent Challenge — v42 score-aware optimization research

**Date:** 27 October 2026. **Engine:** 0.1.0. **Status:** experimental; NOT an accepted replacement for the officially evaluated v23 controller.

## Source and target

The only source controller for v42 is the exact `Morare_Bokgoshi_decision_time_optimized.py` (v23), which achieved #4/268 in the user's reported official evaluation: 2,955 points from 1,056 fixtures (969W–48D–39L); 0.205 ms mean decision time; 9 reliability events. The original v23 is provided unchanged as `PROTECTED_v23.py`.

Required official goal: <0.1025 ms/decision (more than 50% lower), with no loss of competitive performance. **Not achieved yet.** Official v42 results are not available.

## Exactly what changed

- At the *end* of the v23 source, change only `_CRUISE_LEAD` from `5` to `2`, keeping the existing cruise implementation and all other tactical calculations intact. This uses v23's built-in cheaper game-management strategy when ahead by two goals instead of five, provided its original safety gates are satisfied.
- Change the version metadata to identify the experimental file.
- In tied games, games where trailing, and games ahead by only one goal, the same v23 route is used. Once the required lead/field conditions stop holding, the original full-strength path runs.

This prioritizes **league points** but can reduce goal margin or change results; it is not semantics-preserving and requires actual-league testing before promotion.

## Local paired comparisons

The supplied SDK runs on this machine, not the official leaderboard host. These local times must not be extrapolated as absolute live timing promises.

| Test and exact seed set | v42 result | Protected v23 comparison |
|---|---|---|
| Tactical, seeds 10150–10159, 10 games | 10W–0D–0L, 52–0 goals, 30 pts, **0.03089 ms** | 10W–0D–0L, 52–0 goals, 30 pts, **0.04016 ms** |
| v42 vs v23, seeds 10300–10311, mirrored, 24 games | 6W–12D–6L, 22–24 goals, **0.05996 ms** | Opposing v23 mean **0.06031 ms** |
| v42 vs original `team(9).py`, seeds 10500–10509, mirrored, 20 games | 6W–10D–4L (28 pts), 25–22 goals, **0.06115 ms**, 1 reliability event | v23 vs the same original and seeds: 6W–10D–4L (28 pts), 26–23 goals, **0.06531 ms**, 0 events; the opposing original recorded 1 event in each separate run |
| v42 vs original `team(9).py`, seeds 9510–9517, mirrored, 16 games | 5W–1D–10L (16 pts), 15–18 goals | v23 vs original, same seeds: 4W–2D–10L (14 pts), 15–21 goals |

**Interpretation:** The 23.1% gain against Tactical is encouraging, but improvements largely occur after a lead. Close-match speed was essentially unchanged. The cross-opponent 20-game sample matched v23 league points but also had one reliability event. Not enough to infer equal performance against all leaderboard teams.

## SDK validation

Command (with the supplied engine bootstrapped):

```python
from soccer.validate import validate
r = validate('Morare_Bokgoshi_v42_lead2_RESEARCH.py:MyTeam', opponent='tactical', seeds=(1001,1002,1003,1004,1005), ticks=1000)
print(r.render())
```

Results: **PASSED**; 5,000 decisions; 0 exceptions; 0 missed deadlines; 0 missing player actions; 0 nonfinite values. Mean 0.046 ms; slowest 2.108 ms. The validation timing differs from the paired Tactical tests because they used different seeds and measurement conditions.

## Rejected experiments

- Additional event-driven rebuilds required recalculating enough state that they were slower than v23. Removed.
- Guarded defensive action reuse improved time by roughly 14–26% in some small tests but hurt results against the original controller; rejected.
- Triggering cruise after **one** goal proved too risky: on 20 matched games against the original (seeds 10700–10709), lead-one cruise scored 24 points versus 27 for v23; rejected.
- Expanding loose-ball action reuse showed unstable results and insufficient benefit; rejected.
- Lead-two with expanded defensive reuse also harmed cross-opponent performance; rejected.

## Acceptance decision

**Keep official v23 protected and leave v37-D6's pending live evaluation undisturbed.** v42 is a reproducible score-aware research candidate, not proven to meet the user's desired >50% live speed gain. After live evaluation of any candidate, compare normalized points/match, matched fixtures, W-D-L, mean decision time, and reliability to protected v23.
