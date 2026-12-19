# v27 follow-up research result

The completed live v26 row failed the protected benchmark: **5,594 points**, 1,841 wins, 71 draws and 38 losses in 1,950 matches, with 0 exceptions and 37 timeouts. This is 38 points below the user-supplied v25 result of 5,632 (1,862-46-42, 66 reliability events). V25 remains the proven live fallback. A fresh same-league v25 rerun was unavailable, so the difference is a threshold comparison rather than a controlled causal estimate.

The frozen **v27** candidate supports a local improvement on new held-out fixtures. Its live result remains unverified; neither 5,705 points / >97% wins nor the perfect 5,850-point season has been achieved or claimed. No submission was made by this agent.

## Submission and protection

Use `Morare_Bokgoshi_v27_stall_release.py` as `team.py`. It defines one `MyTeam(TeamController)` and uses only `math` and the supplied soccer SDK. Release SHA-256: `dcf1107a16579f71bee6c5608f9c199a9b131d1e5e4cbc75849c6fc46d9c14c0`. The supplied SDK engine and profile remain 0.1.0 / `372990895c7eca2a`.

`baseline/Morare_Bokgoshi_v25_original.py` is byte-identical to the upload: `fb12efc664de0007027424ae90ca7537b170cb1dbabbf0286bf45bbe875f19a8`. The previously delivered v26 is also unchanged. Keep the original v25 available for rollback; v27 is a candidate for a live test, not a proven replacement.

## What changed

V27 starts from protected v25 and retains its original arrival estimates, ball-chaser selection, passes, shooting, formation, keeper and goal-side press. It excludes v26's unconditional interception changes after the failed live season. The new mechanism tracks whether the ball remains within three units of an anchor. While tied or trailing, it considers a screened full-power release after 60 ticks near an end wall, or 100 ticks elsewhere away from the centre spot. It checks 24 directions for self-blocking, predicted opponent contact, boundary effects and direct own-goal risk, then applies v25's existing own-goal guard. It does not claim an exact collision forecast.

The change has a recorded native-engine example: DeepScreen, seed 51047, physical side 1, kickoff 0. V25 drew 0-0; v27 won 4-0. Frames were identical before the first release at tick 628, and both scores reproduced. That example explains the mechanism; it is not a league performance estimate. A separate v26 deadlock was repaired from 0-0 to 1-0 during development.

## Selection and fresh validation

Sixteen separate experimental policies are retained. The selected v25-based release gained 35 points on 1,536 matched development fixtures. It converted 16 draws and one loss to wins, with no point regressions in that comparison. The independent pressure pool contributed +33; the mixed pool contributed +2. The development 95% seed-block interval was +0.0137 to +0.0326 points per match, conditional on those pools.

Several v26-derived alternatives scored more local points. They were not promoted because those gains were concentrated in a synthetic pool that had already failed to predict the live v26 result. The selected change provided a narrower, measured repair on the protected live baseline. Signed arrival plus release gave +45 development points but its interval included no gain. V26 plus release gave +156; this does not establish full-league superiority. The selection rationale and checksum were frozen before any new held-out results in `selection.json`. No strategy tuning followed validation.

Held-out seeds are 810000-810127 (pressure), 820000-820047 (mixed), and 830000-830007 (regression). Every seed plays both physical sides and both independent kickoff assignments, for the complete 2,400 ticks with the enforced 20 ms deadline. The validation covers 26 opponent specifications: eight SDK opponents, thirteen independent original archetypes, the exact v25 and v26, and three explicitly labelled v25-derived adversaries. These are not competitor replicas. The pools deliberately stress difficult styles and do not represent league frequencies.

| Controller | Matches | W-D-L | Points | GF-GA | Errors / timeouts |
|---|---:|---:|---:|---:|---:|
| v25 | 3,232 | 2,439-415-378 | 7,732 | 11,751-1,596 | 0 / 11 |
| v26 | 3,232 | 2,444-435-353 | 7,767 | 11,854-1,563 | 0 / 10 |
| v27 | 3,232 | 2,477-377-378 | 7,808 | 11,919-1,602 | 0 / 11 |

V27 changes points versus v25 by **+76**, or +0.02351 per match. A 10,000-resample bootstrap of whole seed blocks, stratified by fixed opponent pool, gives a 95% interval of **[+0.01609, +0.03156]**. This is conditional on the test pool and is not a live-season forecast. V26 is included as a control because it demonstrates why local points alone cannot decide promotion.

The paired transitions include 40 draws becoming wins and 2 wins becoming draws. The loss count is unchanged. Own-goal counts are 39 for v25 and 41 for v27; changing later trajectories can still create defensive costs. Raw records and re-recordings of the point regressions are retained.

Both regressions were against CrowdedPress and reproduced without original deadline misses: seed 810002, side 1 / kickoff 0, changed 3-1 to 1-1; seed 810040, side 1 / kickoff 1, changed 2-0 to 0-0. The detector can treat a slowly contested attack as a stall and release it prematurely. Those failures remain in the held-out score, and no tuning followed them.

Some initial diagnostic recorder files failed to decode after recording completed. The final four regression recordings are separate disk snapshots, each independently decoded to 2,401 frames in a fresh process. The recording harness now performs that check; failed-attempt notes are retained. This issue did not change competitive result records.

| Held-out pool | Fixtures per controller | v25 points | v26 points | v27 points | v27 minus v25 |
|---|---:|---:|---:|---:|---:|
| pressure | 1,536 | 4,504 | 4,522 | 4,576 | +72 |
| mixed | 1,152 | 1,600 | 1,617 | 1,602 | +2 |
| regression | 544 | 1,628 | 1,628 | 1,630 | +2 |

V27 decision time in these competitive held-out fixtures averaged 0.0870 ms, with maximum 142.321 ms. The SDK acceptance validator passed 12,000 decisions across five full games: zero exceptions, deadline overruns, missing actions or non-finite values. Its maximum was 18.845 ms; it warned that this left limited headroom on a loaded server. Separate timing diagnostics measured the actual release at about 0.325 ms, but also exposed occasional expensive/waiting decisions. Competitive timeout counts are retained above; no zero-timeout guarantee is made.

A total of **24,224 full competitive fixtures** were executed in this follow-up, excluding validators, timing diagnostics and trajectory re-recordings. Every scored fixture completed 2,400 ticks under the same configuration; source checksums, raw results, timing and action-validation counters are retained. `results/integrity_checks.json` identifies every batch and checks disjoint seed sets. The earlier v26 research is separate and is not counted again.

## Public replay evidence and limits

The saved live run completed 2026-10-17T13:57:08Z. The table reports 196 teams and 186,060 counted league fixtures; this agrees with half the sum of team match counts. The 1,950 returned Morare rows independently reproduce its standing. Public entrant metadata does not reveal a controller checksum; the v26 identification relies on the user's upload/evaluation confirmation. No team Python download was requested.

Eight initial replay requests timed out. The cloud Bohlale viewer later displayed real frames, and bounded retries returned all eight structured payloads: **19,208 actual frames**, all analyzed. 6 report score agreement. Owen and Athalia explicitly report mismatches and are not used to explain their listed results. Even agreement only confirms the score, not exact historical trajectories. Initial timeouts and successful retries are both recorded.

The score-consistent Bohlale 0-0 had no sustained stall under the chosen detector; its goalkeeper averaged 8.64 units off the goal and its outfield stayed deeper when defending. None of the six score-consistent sampled paths activated the new release in fixed-state queries. The mechanism therefore addresses a verified local failure, not every observed live draw. Four current scoreless samples showed few goal-bound opportunities in our fixed-state controller diagnostic, but those are not counterfactual matches or official shot counts. Public possession labels and territory alone did not explain the points deficit.

The new independent PerspectiveWall test holds both baselines to frequent draws by covering the current goal angle with five reactive screens. It is an intentionally extreme coverage stress test; it has no competitive attack and must not be treated as a named league team's policy. Other new independent teams were easy for both baselines. This limitation is retained rather than concealed by aggregate wins.

## Rejected experiments and remaining risks

The initial 256-fixture screen rejected looser late shooting (-17 points versus v25), a hybrid ball race (-39), scalar-to-vector shot changes (-4), and a pressured finish after pass rejection (-21). Coordinated recycling and staggered support had no convincing broad gain. The packed-defence carry-opening fix did not justify its extra complexity in the larger mixed pool. All sources, hypotheses and failed results are included. There was no held-out tuning of those rejected alternatives.

The principal risk remains generalization. The live sample exposes compact-defence failures that the stall repair does not resolve. A synthetic point gain can fail in the league, as v26 demonstrated. A rare release can surrender possession or change a tie into a loss; the own-goal guard and new validation reduce uncertainty without eliminating that risk. Wall-clock timeouts still occur. The final controller is frozen; any subsequent change needs fresh held-out seeds.

## Reproduce and next step

From the extracted package root, run `python iterations/v27/run_frozen_validation.py --out iterations/v27/results/reproduced_validation --workers 4`. The three pools can be run separately with `--pools pressure`, `mixed`, or `regression`. Do not tune on the recorded validation seeds. `tools/evaluate.py` supports other fresh seeds, both sides/kickoffs and optional full trajectory recording.

`iterations/v27/trace_releases.py` reproduces the paired development trajectory; `profile_controller.py` measures actual CPU/wall timing. `tools/analyze_replays.py` processes actual public/native frames. `replay_decisions.py` reconstructs rounded public observations and queries only our own controllers; it never loads an opponent policy and cannot predict a changed match result. Cached public data and provenance notes are included.

The next external step is a user-run live evaluation of this exact v27 file as `team.py`. Compare its complete 1,950-match points, W-D-L, reliability and weak pairings against the protected 5,632-point benchmark and current opponents. Keep v25 for rollback. Nothing has been submitted by this agent.
