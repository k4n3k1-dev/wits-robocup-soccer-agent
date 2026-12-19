# Agent architecture and decision model

## Runtime contract

The controller implements the Soccer SDK's `TeamController` interface and exposes a `MyTeam` class. The engine supplies an observation for the current decision; the controller derives player and ball state, chooses actions for its team, and returns actions in the SDK-defined format. The SDK remains the authority for exact observation and action schemas.

## Tactical subsystems represented in the development

The codebase evolved through a set of cooperating tactical concerns:

1. **Player movement and positioning** — selecting destinations and movement vectors while respecting the pitch geometry and the controller's role/formation assumptions.
2. **Ball pursuit and race estimation** — choosing a player to contest the ball by estimating who can reach a predicted target first.
3. **Possession and progression** — selecting between carrying, passing and shooting based on space, pressure and attacking position.
4. **Defensive coverage** — goal-side positioning, opponent marking and pressure around the ball and likely receivers.
5. **Goalkeeper behaviour** — positioning relative to the ball and goal, anticipating shot angles and protecting the goal area.
6. **Restarts and kickoffs** — applying dedicated positioning and decision rules for restart situations.
7. **Game-state management** — adjusting risk and computational effort according to score and field position.

These are conceptual subsystem descriptions based on the retained controller and experiment notes. They are not claims that the source is implemented as cleanly separated Python modules; the historical controller is a single-file policy with helper functions and class methods.

## Research direction: prediction before reaction

One recurring development theme was improving estimates of future player and ball movement rather than reacting only to current positions. The v26 research, for example, corrected an arrival-time approximation that discarded negative velocity. When a player is moving away from a target, ignoring the signed velocity can materially underestimate arrival time. The selected change also considered damped coasting and acceleration when selecting a ball chaser, including boundary rebounds.

The v27 research took a different route: it investigated a controlled release when the ball remained trapped near an anchor point. That work included checks for self-blocking, likely opponent contact, boundaries and direct own-goal risk. It was evaluated separately because a release can change possession and create defensive risk.

## Optimisation direction

The v42 candidate explores score-aware decision-time optimisation. Its reported change lowers the threshold for an existing lead-protection/cruise behaviour from five goals to two, under the original safety conditions. The intent is to avoid spending the full tactical computation in a game state where the agent already has a sufficient lead. This is a trade-off: it may reduce decision time or goal margin, and requires live evaluation before promotion.

## Design constraints

- Preserve a known-good baseline before changing behaviour.
- Keep candidate versions separate and named.
- Evaluate points and win/draw/loss outcomes, not just activity metrics.
- Check errors, timeouts, invalid actions and non-finite values.
- Treat local timing as machine-dependent.
- Do not infer a competitor's implementation from public match statistics or replays.
