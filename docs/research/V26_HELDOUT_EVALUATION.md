# Soccer Agent Challenge research result

The frozen candidate improved local match points on the held-out pool. This is **local evidence only**. No live submission was made and no score above the supplied 5,632-point benchmark is claimed. The 5,705-point / >97% target and perfect 5,850-point season remain unverified.

## Deliverables and protected baseline

The complete submission candidate is `Morare_Bokgoshi_v26_momentum_interception.py`, defining exactly one `MyTeam(TeamController)` class. Rename/use it as `team.py`. It needs only the standard library and the supplied soccer SDK. Its frozen SHA-256 is `08bf5ad7b59d6d247769e68a34a2c149a7807887cdc6ef586ed1ef70d17c4677`.

`baseline/Morare_Bokgoshi_v25_original.py` preserves the uploaded original bytes. SHA-256: `fb12efc664de0007027424ae90ca7537b170cb1dbabbf0286bf45bbe875f19a8`. The supplied live benchmark remains 1,862 wins, 46 draws, 42 losses, 5,632 points and 66 reliability events in 1,950 matches. It was not overwritten.

## What changed

The selected mechanism combines two related physics corrections. Arrival estimates retain negative velocity when a player is moving away from a target. Ball-chaser selection also accounts for the full damped coasting vector and acceleration over time, for both ordinary ball flight and boundary rebounds. This replaces the old constant-speed/turn-delay shortcut. The rest of v25's established tactics are preserved, including its original two-unit keeper depth, goal-side pressing, kickoff protection, shot/pass checks and own-goal guard. These estimates remain approximations around collisions and future actions.

An isolated native-engine check gives a concrete cause: a player moving away at speed 8, with a target 10 units ahead and arrival radius 1.936, took 33 ticks to arrive. Original v25 estimated 25; signed momentum estimated 32. Starting at rest gave 26 actual versus 25 estimated, and moving toward the target gave 21 for both. The audit is reproducible with `tools/audit_arrival.py`.

## Reproducible evaluation

A total of **21,712 competitive full matches** were executed in recorded evaluation batches, excluding deliberate failure probes and additional trajectory re-recordings. The eight SDK opponents were supplemented with seven original independent archetypes and three clearly labelled v25-derived adversaries, plus the protected v25 itself: 19 distinct opponent specifications. None contains competitor source code or claims to reproduce a competitor exactly.

All competitive matches use engine 0.1.0, hash `372990895c7eca2a`, 2,400 ticks and a 20 ms deadline. Each seed plays all four combinations of physical side and kickoff team. Development and validation seeds are disjoint. Every batch includes source hashes, arguments and complete raw records in JSONL, CSV and JSON summaries. Every scored competitive fixture ended by the normal time limit: non-time-limit count 0.

Twenty-two separate candidate source files were retained. A common 1,280-fixture development comparison selected v26 at 2,849 points versus v25's 2,779. That development interval still included no improvement, so the controller was frozen before testing seeds 610000-610119 and 710000-710009. Its strategy was not changed after viewing held-out outcomes.

### Held-out result

| Controller | Matches | Wins | Draws | Losses | Points | GF-GA | Errors / timeouts |
|---|---:|---:|---:|---:|---:|---:|---:|
| Protected v25 | 2,960 | 1,714 | 558 | 688 | 5,700 | 9,518-2,747 | 0 / 10 |
| Frozen v26 candidate | 2,960 | 1,801 | 529 | 630 | 5,932 | 9,655-2,649 | 0 / 4 |

The candidate changes points by **+232**, or +0.0784 points per match. A 10,000-resample bootstrap of whole seed blocks, stratified by opponent pool, gives a 95% interval of **[+0.0051, +0.1503]** points per match. This uncertainty estimate is conditional on the fixed test pool. It is not a forecast of league points.

| Pool | Matches per controller | v25 points | Candidate points | Change |
|---|---:|---:|---:|---:|
| strong | 2,400 | 4,026 | 4,256 | +230 |
| regression | 560 | 1,674 | 1,676 | +2 |

Candidate decision time averaged 0.0765 ms, maximum 57.309 ms, against a 20 ms wall-clock deadline. v25 averaged 0.0775 ms, maximum 147.692 ms. Separately, the SDK interface validator passed all 12,000 candidate decisions across five full matches, with zero exceptions, deadline overruns, missing actions or non-finite values; its slowest decision was 2.517 ms.

Development batches include occasional wall-clock deadline misses under concurrent worker load; they remain visible in the data. No claim is made that local timing predicts server timing. See `results/heldout` for the validation counts and every raw record.

## Experiments rejected or limited

- Four-unit keeper depth looked promising early (433 versus 402 points over 240 fixtures) but regressed in the common larger pool (2,766 versus 2,779). It was rejected as a standalone change.
- More permissive shooting and closer support reduced initial points (314 and 315 versus 328 in the same 128-fixture screen).
- Attack-only end-wall recycling gave only 412 versus 410 points over 200 fixtures; combining it with keeper depth also failed to justify inclusion.
- More elaborate keeper interception reach produced nearly identical outcomes; forecasting opponent bodies in clearance guards added no convincing gain.
- The full-vector pass-arrival variant and keeper combinations did not beat the selected momentum/race combination in the common development pool. The complete unsuccessful experiment definitions, sources and comparisons are retained.

## Public competition evidence

The saved snapshot describes the ladder completed at 2026-10-17T12:54:37Z: **186,060 counted matches and 196 teams**. This agrees with half the sum of team match counts (186,060). Morare's endpoint returned 1,950 match rows and 195 pairings. The snapshot's Morare row was 5,604 points (1,853-45-52), distinct from the supplied protected historical benchmark. The entire league replay inventory was not downloaded or verified individually.

Eleven public replay payloads supplied **26,411 actual frames**, all processed. Seven reported score agreement; four explicitly flagged a mismatch with their listed results, covering both sampled Athalia and both sampled Pumelela fixtures. Those returned trajectories are not used to explain their recorded losses. Even score agreement does not prove identical historical trajectories or controller bytes.

In the two score-consistent Bohlale samples, the observed keeper averaged about 10 units off its goal, versus roughly 2 for the Morare-labelled side. In the score-consistent Bohlale/Owen samples, goal-linked final kicks were followed by goals after 5-20 ticks. These measurements motivated tests of keeper placement, which the larger local comparison rejected as a standalone change. A score-consistent 0-0 against Caleb showed the Morare-labelled attack pinned near the attacking end wall with approximately 97% of frames naming one of its possession players; a local HighPress draw separately showed a defensive end-wall trap. Possession alone therefore failed to diagnose match-point performance.

The cloud browser displayed actual Athalia replay frames and their mismatch warning. Later the live ladder changed, and a previously downloaded Bohlale replay ID stopped resolving. Two additional public replay requests timed out and were not counted as viewed. Additional frame analysis records 34 observed restart windows and 86 possession transitions, with score-state positioning summaries in `results/public_tactics.json`. Cached raw frames and provenance notes are retained in `public/`. No competitor Python source was obtained, inspected or inferred. Only public behaviour was measured.

## Remaining risks and next executable step

The opponent pool is synthetic and includes several v25-derived adversaries. Its difficult styles do not fully represent Athalia, Bohlale, Owen, Pumelela or the rest of the league. Some weaker independent opponents are easy for both controllers. HighPress regressed by 16 points, and CrowdedPress by 2, despite the aggregate gain. A local improvement, including head-to-head gains, cannot establish a live league improvement. The candidate still has 1,159 non-wins in held-out testing. Live opponent changes, source/formation differences in regenerated public replays, hardware timing and collision-prediction error remain material risks.

Reproduce the frozen test with `python tools/run_validation.py --out results/reproduced_validation --workers 4`. Record specific failures with `tools/capture_failures.py` and analyze actual frames with `tools/analyze_replays.py`. Any later tuning needs new validation seeds.

The next external step is an explicitly authorized live evaluation of the frozen candidate as `team.py`. Keep the exact original v25 available for reversion and compare match points under the same current league conditions. No website submission or message was sent.

### Per-opponent held-out comparison

| Opponent specification | Matches | Candidate W-D-L | v25 points | Candidate points | Change |
|---|---:|---:|---:|---:|---:|
| Morare_Bokgoshi_v25_original.py | 480 | 202-125-153 | 655 | 731 | +76 |
| advanced_keeper.py | 480 | 201-121-158 | 633 | 724 | +91 |
| archetypes.py:CompactCounter | 40 | 40-0-0 | 120 | 120 | +0 |
| archetypes.py:CrowdedPress | 40 | 38-2-0 | 118 | 116 | -2 |
| archetypes.py:DirectShooter | 40 | 40-0-0 | 118 | 120 | +2 |
| archetypes.py:GoalWall | 40 | 40-0-0 | 120 | 120 | +0 |
| archetypes.py:HighPress | 480 | 448-32-0 | 1392 | 1376 | -16 |
| archetypes.py:StaticWall | 40 | 40-0-0 | 118 | 120 | +2 |
| archetypes.py:WidePossession | 40 | 40-0-0 | 120 | 120 | +0 |
| direct_v25.py | 480 | 215-134-131 | 730 | 779 | +49 |
| fast_restart.py | 480 | 177-115-188 | 616 | 646 | +30 |
| balanced | 40 | 40-0-0 | 120 | 120 | +0 |
| ball_chaser | 40 | 40-0-0 | 120 | 120 | +0 |
| do_nothing | 40 | 40-0-0 | 120 | 120 | +0 |
| man_marking | 40 | 40-0-0 | 120 | 120 | +0 |
| possession | 40 | 40-0-0 | 120 | 120 | +0 |
| random_legal | 40 | 40-0-0 | 120 | 120 | +0 |
| structured_attack | 40 | 40-0-0 | 120 | 120 | +0 |
| tactical | 40 | 40-0-0 | 120 | 120 | +0 |
