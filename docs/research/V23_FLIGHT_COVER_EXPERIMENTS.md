# Morare_Bokgoshi v23: measured results

The selected version improves over the attached v22 in local testing. **A 99% live league win rate has not been demonstrated.** The bundled reference teams are much weaker than the best student submissions, so beating them is a regression check rather than proof of league dominance.

## Use the team

Copy `Morare_Bokgoshi_v23_flight_cover.py` over `my-team/team.py` in your supplied Soccer Agent Challenge folder. Keep your own `team.toml` and its existing member details. Set its version to `23` if it has a version field. The controller class remains `MyTeam`, and the team name remains `Morare_Bokgoshi`.

No additional packages are required. The submission imports only `math` and the supplied `soccer` SDK. It is 71,268 bytes, below the 256 KiB code limit.

## What changed

1. **Shot selection follows the ball's flight.** The controller forecasts the launched ball under friction, then checks whether defenders can reach it at successive points. It includes their current velocities, acceleration, speed limit and kick cooldowns. Shot thresholds were recalibrated for this model.
2. **The goalkeeper continues responding to incoming shots.** Previously, a possible future opponent contact could cancel a save calculation even while the ball was heading into goal. The keeper now continues the save and updates its decision on the next observation.
3. **The deepest defender protects the central shooting lane.** Its position stays inside the cone between the ball and our goal, helping cover cutbacks and fast attacks.
4. **The established structure stays in place.** Passing checks, controlled carries, kickoff protection, the special goal-line-wall treatment and own-goal clearance guards remain from the supplied controller.

More aggressive passing, forced receiving runs, several goalkeeper depths, different marking schemes and denser aim sampling were tested. The final file contains the selected changes, without the experimental switches.

## Fresh-seed results

Every match lasts the full 2,400 ticks under engine 0.1.0 and course configuration hash `372990895c7eca2a`. Each seed is tested on both sides, with the first engine side taking the opening kickoff. Neither controller branches on its assigned side. The same opponents and seeds are used for the original and candidate.

| Test | Games | W–D–L | Win rate | Points | Goals for–against |
|---|---:|---:|---:|---:|---:|
| Original v22, held-out challenge set | 600 | 365–107–128 | 60.83% | 1202 | 1492–719 |
| Selected v23, same challenge set | 600 | 423–91–86 | 70.50% | 1360 | 1615–635 |
| Selected v23 vs original v22, 20 ms deadline | 200 | 94–49–57 | 47.00% | 331 | 398–320 |
| Selected v23 vs eight bundled reference teams | 800 | 800–0–0 | 100.00% | 2400 | 8323–0 |

The held-out challenge set uses seeds **8000–8049**, both sides, against six local opponents. Four are the supplied controller and controlled tactical variations: earlier shooting, patient play and wide support. Two are explicit stress tests: four stationary goal-line defenders and aggressive double pressing. These are local test opponents; **they are not copies of Athalia, Owen, Bohlale or any other student submission**.

| Local opponent, 100 games each | Original W–D–L | Selected W–D–L | Points |
|---|---:|---:|---:|
| Attached v22 | 39–22–39 | 50–22–28 | 139 → 172 |
| Earlier shooting | 48–29–23 | 65–17–18 | 173 → 212 |
| Patient play | 42–28–30 | 49–28–23 | 154 → 175 |
| Wide support | 51–19–30 | 68–19–13 | 172 → 223 |
| Goal-line wall | 99–1–0 | 100–0–0 | 298 → 300 |
| Double pressing | 86–8–6 | 91–5–4 | 266 → 278 |

The selected version gains **158 points** and **58 wins** on the 600-match held-out set: +0.263 points per game and +9.67 percentage points in win rate. A paired bootstrap resampling the 50 seed groups gives a 95% interval of **+0.157 to +0.367 points per game**, and **+5.50 to +13.83 percentage points in win rate**. This interval describes this local test distribution; it does not estimate a live league score.

Development screening tried multiple candidates. The final implementation was frozen before the held-out seeds were run. Development and held-out throughput tests use a 1,000 ms timing allowance to avoid process-scheduling delays changing tactical comparisons. The separate head-to-head and SDK validation use the official **20 ms** deadline. No physics settings are changed; the evaluation deadline is excluded from the course physics hash.

## Reliability

The SDK validator reports **PASSED** over five full matches (12,000 decisions). Its complete output is in `results/sdk_validation.json` in the evaluation archive. The official-deadline head-to-head reports 0 exceptions, 1 missed deadline and 0 kickoff fouls. The affected seed was rerun on both sides: both reruns completed without a timeout, and the slowest measured decision was 2.12 ms. The original timeout is retained in the reported 200-game result; the rerun is included as `results/timing_recheck.json`. Actual runtime depends on the machine running the league.

All selected held-out fixtures finished normally. The cleaned final file was also compared decision by decision with the selected development implementation for a full match: all 2,400 actions matched exactly.

## Live site check

The [Morare team page](https://lamp.ms.wits.ac.za/soccer/#/team/387168-morare-bokgoshi), inspected on 16 October 2026, showed **5,533 points from 1,930 games: 1,826 wins, 55 draws and 49 losses**. That is **94.61% wins**. It also showed 9,964 goals scored, 305 conceded, 14 exceptions or missed deadlines, and no forfeits. The site does not establish whether that live upload is byte-for-byte identical to the attached v22. Those live figures therefore cannot be attributed to the attached file or to this new v23; all local comparisons use the supplied file as their baseline.

| Opponent | Recorded W–D–L | Recorded goals |
|---|---:|---:|
| Athalia Mamba | 2–2–6 | 10–28 |
| Owen Pace | 1–1–8 | 3–17 |
| Bohlale Mabonga | 0–2–8 | 6–17 |
| Ndumiso Skhosana | 2–5–3 | 5–8 |
| Adrian Draxl | 4–3–3 | 7–5 |
| Makoena Mabotja | 5–5–0 | 8–1 |

Across the first three pairings the live team averaged only 1.3–1.4 shots per game. Their replays were inspected for attacking and defensive structure. The Owen and Athalia replay viewers explicitly warned that their regenerated replays no longer reproduce the recorded results; those replays were not treated as exact reconstructions of the table's losses.

Replays inspected: [Bohlale, seed 1007](https://lamp.ms.wits.ac.za/soccer/#/watch/ladder%2Fm-1b494d895ccddcce), [Owen, seed 1001](https://lamp.ms.wits.ac.za/soccer/#/watch/ladder%2Fm-7827fd4f8b097517), and [Athalia, seed 1001](https://lamp.ms.wits.ac.za/soccer/#/watch/ladder%2Fm-1dbea24bfdc20b56).

At a fixed total of 1,930 games, 99% wins requires at least **1,911 wins**, 85 more than the inspected snapshot. Reaching that target requires converting draws across the wider league as well as improving the strongest matchups. This file is a tested next candidate, not a guarantee that those 85 games will change outcome.

## Reproduce the local checks

The evaluation archive includes the exact selected file, the original attached controller, six local test opponents, the evaluation scripts and raw final results. Unzip the supplied course SDK into `engine_project/` beside `work/`, so the SDK is at `engine_project/soccer-student-0.1.0/`. From that folder, run:

```bash
python work/holdout.py
python work/benchmark.py --team deliverables/Morare_Bokgoshi_v23_flight_cover.py --opponents work/baseline.py --start 10000 --seeds 100 --workers 1 --deadline 20 --out results/head_to_head_recheck.json
```

The first command reproduces the held-out challenge set. The second plays 200 head-to-head matches at the course deadline. Timings can vary with system load.

Team SHA-256: `7493b4cebc5ab0d93dfd38a79ce42e574450bb1dafcf3529b5eb90b26fdec6ad`.
