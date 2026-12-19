# Wits Autonomous Soccer Agent

**Advanced Analysis and Algorithms (AAA) project · Wits University**  
**Author:** Morare Bokgoshi  
**Language:** Python  
**Environment:** Wits Soccer Agent Challenge, engine 0.1.0

An autonomous 5-a-side football agent developed for the Wits Soccer Agent Challenge. The project combines game-state analysis, tactical decision-making, lightweight motion prediction, competitive experimentation and performance profiling.

The repository is organised to make the engineering process reviewable: the protected controller is kept separate from research candidates, experiment reports explain why changes were accepted or rejected, and measured results are labelled by evaluation environment.

> **Evidence policy:** local simulation results are not presented as official leaderboard results. Candidate versions are not described as league-proven unless an official evaluation establishes that. See [Evaluation and evidence](docs/EVALUATION_AND_EVIDENCE.md).

## Project highlights

- Built a Python `MyTeam` controller against the supplied Soccer Agent SDK.
- Developed and iterated on attacking, defensive, goalkeeper, restart, ball-race and game-management behaviour.
- Used opponent profiling and controlled local match experiments to identify tactical weaknesses.
- Compared candidate policies against a protected baseline rather than overwriting the known reference implementation.
- Retained rejected experiments and regression findings to make the decision process auditable.
- Explored decision-time optimisation while treating competitive performance and reliability as constraints.

## Repository map

```text
.
├── agent/
│   └── Morare_Bokgoshi_v42_lead2_RESEARCH.py  # Later experimental candidate
├── baseline/
│   └── PROTECTED_v23.py                       # Preserved reference controller
├── docs/
│   ├── ARCHITECTURE.md
│   ├── DEVELOPMENT_LOG.md
│   ├── EVALUATION_AND_EVIDENCE.md
│   ├── LOCAL_VALIDATION_SMOKE_TEST.md
│   └── research/
│       ├── V23_OPPONENT_ANALYSIS.md
│       ├── V23_FLIGHT_COVER_EXPERIMENTS.md
│       ├── V26_HELDOUT_EVALUATION.md
│       ├── V27_EVALUATION.md
│       └── V42_SPEED_RESEARCH.md
├── vendor/
│   └── README.md
├── .gitignore
└── README.md
```

## Quick start

The Wits Soccer Agent SDK is a course-provided dependency and is intentionally not redistributed in this repository. Obtain the authorised SDK release from the course/competition source, then follow its own setup instructions.

1. Install the Python version required by the supplied SDK.
2. Extract the SDK and install/activate its environment as described in the SDK guide.
3. Make the SDK's `soccer` package importable.
4. Validate the candidate using the SDK's validator before running matches.

Example validation pattern (the exact command may vary by SDK release):

```python
from soccer.validate import validate

result = validate(
    "agent/Morare_Bokgoshi_v42_lead2_RESEARCH.py:MyTeam",
    opponent="tactical",
    seeds=(1001, 1002, 1003, 1004, 1005),
    ticks=1000,
)
print(result.render())
```

A fresh smoke test was also run while preparing this repository: both v42 and protected v23 passed 200 decisions with zero exceptions, deadline overruns, missing actions or non-finite values. The v42 research record separately documents a historical 5,000-decision SDK validation. See [the smoke-test record](docs/LOCAL_VALIDATION_SMOKE_TEST.md).

## Which controller should I inspect?

- **For the preserved reference:** `baseline/PROTECTED_v23.py`.
- **For the later experimental speed candidate:** `agent/Morare_Bokgoshi_v42_lead2_RESEARCH.py`.
- **For the reasoning behind the versions:** start with `docs/DEVELOPMENT_LOG.md`, then read the linked reports under `docs/research/`.

The v42 file is a research candidate, not an officially accepted replacement. Its own report explicitly records that the targeted greater-than-50% live decision-time reduction was not yet achieved and that official v42 results were unavailable.

## Technical areas demonstrated

- Python object-oriented design and controller interfaces
- State-based decision systems and tactical heuristics
- Geometry, vectors, motion and arrival-time estimation
- Game AI for a real-time, multi-agent environment
- Experimental design, matched-seed comparisons and regression testing
- Runtime profiling, reliability checks and optimisation trade-offs
- Technical reporting and evidence-based engineering decisions

## Author

**Morare Bokgoshi**  
BSc Computer Science and Computational Applications, University of the Witwatersrand

