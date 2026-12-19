# Evaluation, results and evidence boundaries

## Why results are separated

This project has multiple generations of controller and several kinds of evaluation. Official league snapshots, local SDK simulations, isolated mechanics checks and interface validation answer different questions. They must not be combined into one headline statistic.

## Selected recorded results

| Work | Evaluation | Recorded result | Correct interpretation |
|---|---|---|---|
| v23 flight-cover experiment | 600 local held-out matches | Selected candidate +158 points and +58 wins versus its comparison controller | Local result on the stated test set; not a league result |
| v26 momentum/race candidate | 2,960 local held-out matches per controller | v26: 5,932 points; protected v25: 5,700 | Local result on a fixed synthetic/opponent pool |
| v27 stall-release candidate | 3,232 local held-out matches per controller | v27: 7,808 points; v25: 7,732 | Local result; report retains regressions and pool limitations |
| v42 lead-two speed candidate | Small local tactical and paired comparisons | Tactical test: 0.03089 ms mean decision time; v23 comparison: 0.05996 ms for v42 | Machine- and test-dependent local timing; no official v42 result |

The full reports contain the seed ranges, pool composition, W-D-L, goals, errors/timeouts and methodology where available. Read those reports before quoting a metric.

## Official competition figures

Historical official snapshots were supplied during development and changed over time. One retained v42 report identifies a v23 official evaluation of 2,955 points over 1,056 fixtures (969 wins, 48 draws, 39 losses), with 0.205 ms mean decision time and 9 reliability events. Other historical snapshots in earlier reports describe different submission states and match counts. They are not directly interchangeable.

No official v42 result is present in the retained evidence. Do not label the v42 local result as an official ranking, and do not claim that v42 replaced the protected official controller.

## Reproducibility and limitations

- The v42 report records the SDK version as 0.1.0 and reports a five-game, 5,000-decision SDK validation.
- Some historical research reports reference raw result directories and tools that were part of larger working packages but are not included in this focused public repository. The reports are retained as research records, not represented as a fully self-contained reproduction bundle.
- The local opponent pool includes synthetic archetypes and variants derived from the team's own policy. These are not exact replicas of named competitors.
- Local decision-time measurements depend on machine load, interpreter, SDK build and measurement method.
- The source file names and version labels are historical identifiers; inspect the code and report together before treating a file as a release.

## Recommended claims for a CV or interview

Accurate phrasing:

> Developed and experimentally evaluated a Python autonomous soccer agent for the Wits Soccer Agent Challenge. Iterated on tactical decision-making, motion/arrival-time estimation, defensive positioning and score-aware runtime optimisation. Used protected baselines, matched-seed local simulations and SDK validation to compare candidate policies and document regressions.

Avoid claims such as “won the competition”, “officially ranked #1”, “guaranteed 98% win rate” or “cut official runtime by 50%” unless separate official evidence is obtained.
