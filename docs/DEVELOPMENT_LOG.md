# Development history

This is a condensed, evidence-led account of the work retained for the project. The repository includes detailed reports for selected experiments; it does not claim to be a complete export of every intermediate source file or every development conversation.

## 1. Establishing a competitive baseline

The early work focused on understanding the supplied engine and SDK, building a valid `MyTeam` controller, and preserving a known working implementation. The controller grew into a multi-part tactical policy covering movement, ball pursuit, passing, shooting, defensive marking, goalkeeper positioning and restarts.

A recurring engineering rule was to preserve the current baseline and test changes in separate candidate files. This reduced the risk of losing a working strategy when an experiment performed poorly.

## 2. Opponent analysis and flight-cover experiments

Opponent statistics were compared using rates and shared match contexts rather than treating raw totals as directly comparable. The analysis produced hypotheses about field progression, passing lanes and defensive coverage. These were treated as hypotheses because opponent source code was not available.

The flight-cover experiments tested alternative defensive and attacking behaviours against local opponents. The retained report records matched 600-game results for a selected candidate and a bootstrap interval, alongside SDK validation and the limits of translating local tests into official league outcomes.

See:
- [Opponent-profile analysis](research/V23_OPPONENT_ANALYSIS.md)
- [Flight-cover experiments and results](research/V23_FLIGHT_COVER_EXPERIMENTS.md)

## 3. v26: momentum-aware arrival and ball-race estimation

The v26 research addressed a concrete modelling error: an arrival estimator that treated a player moving away from a target too optimistically. The updated estimator retained signed velocity, and ball-chaser selection accounted for damped coasting and acceleration. The report documents an isolated engine check and a frozen held-out comparison against protected v25.

The held-out comparison reported 2,960 matches per controller. v26 scored 5,932 local points against v25's 5,700 on that fixed pool. This is a local benchmark result, not an official league result. The report also records regressions, timeout observations, and the limitations of its synthetic opponent pool.

See [v26 held-out evaluation](research/V26_HELDOUT_EVALUATION.md).

## 4. v27: stalled-ball release research

The v27 candidate returned to the protected v25 policy and investigated a narrow intervention for situations where the ball remained near an anchor point for an extended period. It checked candidate release directions for self-blocking, opponent contact, boundary effects and own-goal risk.

The report documents a fresh held-out comparison across pressure, mixed and regression pools. It also retains two reproduced regression examples and discusses why synthetic opponent pools do not fully represent the live competition. The v27 live result was not verified in the retained report.

See [v27 evaluation](research/V27_EVALUATION.md).

## 5. v42: score-aware decision-time optimisation

The v42 package preserves the v23 reference and changes the cruise/lead threshold from five goals to two, subject to the existing safety gates. It reports local tactical and paired comparisons, plus SDK validation across 5,000 decisions.

The results are deliberately not overstated: the target of more than 50% lower official decision time was not achieved, close-match speed was essentially unchanged in one comparison, and official v42 results were unavailable. The recommendation was to keep the official v23 controller protected and treat v42 as an experimental candidate.

See [v42 speed research](research/V42_SPEED_RESEARCH.md).

## Engineering lessons

- A plausible heuristic is only a hypothesis until tested.
- Preserve the reference implementation and isolate each candidate.
- Use matched seeds and both physical sides where possible.
- Separate development and held-out validation seeds.
- Record failures and rejected changes rather than hiding them.
- A local win-rate or points improvement does not guarantee an official-league improvement.
- Optimisation must be evaluated alongside tactical quality and reliability.
