# Genetic Algorithms

The purpose of this repository is to hold the developers' work on improving genetic algorithm (GA) optimization by adding sexual selection.  In the sexual-selection GA (SSGA), fitness scores the critical requirements and alone decides survival and elitism, while "attractiveness" scores a second, nice-to-have indicator and decides which mates the fittest individuals preferentially breed with.

## Contents

| Path | Contents |
|---|---|
| [docs/sexual-selection-ga/report.md](docs/sexual-selection-ga/report.md) | Prototype and benchmark results |
| [docs/sexual-selection-ga/research-plan.md](docs/sexual-selection-ga/research-plan.md) | Research plan, with the changes made during the work |
| [docs/literature-review/](docs/literature-review/) | Literature review of sexual-selection GAs (41 references), briefing, slides and narrated video |
| [ssga/](ssga/) | The SSGA, seven baselines (including NSGA-II and feasibility-first ranking) and four test problems |
| [benchmarks/](benchmarks/) | Scripts that run the benchmark and produce the tables and figures |
| [results/](results/) | Raw results, tables and figures for the tuning runs (seeds 0 to 30) and the confirmation runs (seeds 1000 to 1030) |
| [tests/](tests/) | Unit tests |

## Quick Start

```
pip install -r requirements.txt
python -m pytest tests
python -c "from ssga import PROBLEMS, run; print(run(PROBLEMS['T1'], 'SSGA', seed=0)[0])"
```

Section 9 of the report lists the commands that reproduce every table and figure.
