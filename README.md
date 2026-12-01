# Genetic Algorithms

The purpose of this repository is to hold the developers' work on improving genetic algorithm (GA) optimization by adding sexual selection.  In the sexual-selection GA (SSGA), fitness scores the critical requirements and alone decides survival and elitism, while "attractiveness" scores a second, nice-to-have indicator and decides which mates the fittest individuals preferentially breed with.

## Contents

| Path | Contents |
|---|---|
| [docs/sexual-selection-ga/report.md](docs/sexual-selection-ga/report.md) | Prototype and benchmark results |
| [docs/bwr-toy/report.md](docs/bwr-toy/report.md) | Toy BWR core-loading problem (two-mode linear reactivity, 2D one-group nodal solution, control-rod critical search) and SSGA results on it |
| [docs/reference-optimizer/report.md](docs/reference-optimizer/report.md) | Reference (baseline) GA after Mueterthies et al. for reload and shuffle design on the 240-bundle toy core (`ssga/reference_ga.py`); the proposal is [docs/reference-optimizer/proposal.md](docs/reference-optimizer/proposal.md) |
| [docs/cpga/report.md](docs/cpga/report.md) | Correlated phenotype GA (CPGA): polar-move and fresh-loading genes snapped onto the core and written back, compared with the reference GA (`ssga/cpga.py`); the specification is [docs/cpga/spec.md](docs/cpga/spec.md) |
| [docs/sexual-selection-ga/research-plan.md](docs/sexual-selection-ga/research-plan.md) | Research plan, with the changes made during the work |
| [docs/literature-review/](docs/literature-review/) | Literature review of sexual-selection GAs (41 references), briefing, slides and narrated video |
| [ssga/](ssga/) | The SSGA, seven baselines (including NSGA-II and feasibility-first ranking), four test problems and the toy BWR core-loading problem (`ssga/bwr_toy.py`) |
| [benchmarks/](benchmarks/) | Scripts that run the benchmark and produce the tables and figures |
| [results/](results/) | Raw results, tables and figures for the tuning runs (seeds 0 to 30), the confirmation runs (seeds 1000 to 1030) and the toy BWR runs (seeds 0 to 19) |
| [.quickdev/bwr-toy/bundle/](.quickdev/bwr-toy/bundle/) | Proof-of-concept record for the toy BWR problem: calculations, both independent check rounds and the shortcuts register |
| [.quickdev/reference-ga/bundle/](.quickdev/reference-ga/bundle/) | Proof-of-concept record for the reference GA: calculations, both independent check rounds and the shortcuts register |
| [.quickdev/cpga/bundle/](.quickdev/cpga/bundle/) | Proof-of-concept record for the CPGA: calculations, both independent check rounds and the shortcuts register |
| [tests/](tests/) | Unit tests |

## Quick Start

```
pip install -r requirements.txt
python -m pytest tests
python -c "from ssga import PROBLEMS, run; print(run(PROBLEMS['T1'], 'SSGA', seed=0)[0])"
python -c "from ssga import run; from ssga.bwr_toy import BWR_PROBLEMS; print(run(BWR_PROBLEMS['BWR-cost'], 'SSGA', seed=0)[0])"
python benchmarks/run_reference_ga.py --seed 0
python benchmarks/run_cpga.py --seeds 0 1 2 3 4
```

Section 9 of the report lists the commands that reproduce every table and figure.
