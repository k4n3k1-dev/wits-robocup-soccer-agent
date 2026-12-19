# Morare_Bokgoshi v23 — opponent-profile analysis and evaluation

**Engine:** 0.1.0  
**Baseline:** v22 live 5,534 points / 1,930 matches (1,826W 56D 48L).  
**Target:** 5,650 points (+116 versus v22 at equal match count).  
**Status:** v23 experimental candidate; live leaderboard unverified.

## 1. Source and limitations

Used only the opponent statistics provided in this conversation and the v22 source and Soccer Agent Challenge engine supplied earlier in this conversation. The actual opponent Python programs and their match-event data were not available. Stats snapshots are not necessarily from the exact same evaluation run: some teams played 1,840 matches, others 1,920 or 1,930. Therefore cross-team averages are directional, not controlled causal evidence.

## 2. Opponent profiles

| Controller | Goals/match | Goals allowed/match | Ball control | Attacking territory | Passing distance/match |
|---|---:|---:|---:|---:|---:|
| Morare v22 | 5.16 | 0.15 | 26.7% | 44.1% | 427.1 |
| Athalia Mamba | 5.93 | 0.03 | 12.7% | 58.1% | 440.5 |
| Owen Pace | 4.04 | 0.09 | 9.3% | 54.2% | 329.9 |
| Bohlale Mabonga | 5.20 | 0.05 | 12.8% | 60.3% | 382.9 |
| Kevin Ebrahim | 5.02 | 0.17 | 19.7% | 49.3% | 437.3 |
| Ndumiso Skhosana | 4.68 | 0.20 | 18.6% | 56.2% | 276.5 |
| Muhammad Akhalwaya | 4.88 | 0.18 | 9.6% | 57.8% | 401.3 |

**Hypothesis, not established fact:** Athalia, Owen, and Bohlale achieve better field territory with less possession time, suggesting that fast progression and defending passing receivers merit evaluation before adding shots or pressing. Their low tackles/blocks/interceptions do not themselves establish their defensive algorithm.

Direct rival matchups offer interesting contrasts: Athalia v Owen 3W-5D-2L; Athalia v Bohlale 6W-4D-0L; Kevin v Owen 5W-3D-2L; Kevin v Bohlale 1W-1D-8L. One broad tactical policy may not work equally well against all.

## 3. Only behavioral code change in v23

v22 defensive marking for a non-chasing player normally uses a blend of opposing receiver and ball positions, with a 1-unit goal-side offset. v23, **only when the opponent controls the ball and the ball is between x=-24 and x=25**, uses:

```python
direct_pass_risk = ct == 1 and -24.0 < bx < 25.0
mw = 0.90 if direct_pass_risk else self.MARK_W
back = 3.0 if direct_pass_risk else 1.0
mx = x * mw + bx * (1.0 - mw) - back
```

The existing `my` formula and legal position clipping are retained. Other tactical logic (goalkeeper, shooting, passing, support, kickoffs, second pressing) is unchanged. This is *conditional goal-side marking* intended to keep runners closer to possible long-pass receivers without requiring a broader aggressive press.

## 4. Head-to-head against protected v22

All matches were played locally for the full 2,400-tick match limit with both sides represented and distinct seeds, using the official packaged engine; actual student opponents were **not** present.

| Seed group | Matches | v23 W | Draw | v23 L | v23 decision error/timeouts |
|---|---:|---:|---:|---:|---:|
| Tuning, 608010–608027 | 36 | 21 | 8 | 7 | 1 |
| Holdout A, 608028–608037 | 20 | 6 | 8 | 6 | 0 |
| Holdout B, 613000–613011 | 24 | 11 | 8 | 5 | 2 |
| Holdout C, 617000–617017 | 36 | 18 | 13 | 5 | 0 |
| **Total** | **116** | **56** | **37** | **23** | **3** |
| **Holdouts only** | **80** | **35** | **29** | **16** | **2** |

The local advantage is encouraging, but self-play is not a guarantee of improved results across the live field, and the reported local errors remain a concern.

## 5. Comparison with older versions, same seed schedule

| Opponent | v23 W-D-L | v22 W-D-L | Matches per candidate |
|---|---|---|---:|
| v21 | 10–4–6 | 4–3–13 | 20 |
| v20 | 10–4–6 | 7–5–8 | 20 |

v23 also won all 20 matches against each of the built-in `tactical`, `possession` and `balanced` teams (60 wins). These are much weaker than the strongest student teams and therefore supply only a basic regression test. The `possession` batch logged two local v23 error/timeout events; v22 had one on the same seeds.

## 6. Validator

Official student SDK validator using 7 seeds x 400 ticks: **PASSED**, 2,800 decisions, 0 exceptions, 0 missed deadlines, 0 missing actions, 0 non-finite values; mean decision 0.069 ms and slowest 1.385 ms during validator runs. This does not eliminate the intermittent failures observed in longer local simulations.

## 7. Decision rule

Keep v22's submitted 5,534 as the protected live baseline until the new leaderboard result is available. Promote v23 only if **points** rise materially, its score against Athalia/Owen/Bohlale improves or at least does not worsen without gains elsewhere, and reliability remains acceptable. For the 5,650 goal, improvements must also come from opponents beyond those three: v22's 2W-7D-21L across them can yield at most +77 points if converted to 30 wins.
