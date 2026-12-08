# Genetic Algorithms

The purpose of this repository is to hold the developers' work on improving genetic algorithm (GA) optimization by adding sexual selection.  In the sexual-selection GA (SSGA), fitness scores the critical requirements and alone decides survival and elitism, while "attractiveness" scores a second, nice-to-have indicator and decides which mates the fittest individuals preferentially breed with.

## Contents

| Path | Contents |
|---|---|
| [docs/sexual-selection-ga/report.md](docs/sexual-selection-ga/report.md) | Prototype and benchmark results |
| [docs/bwr-toy/report.md](docs/bwr-toy/report.md) | Toy BWR core-loading problem (two-mode linear reactivity, 2D one-group coarse-mesh finite-difference diffusion solution, control-rod critical search) and SSGA results on it |
| [docs/bwr-toy/manual/bwr-toy-manual.md](docs/bwr-toy/manual/bwr-toy-manual.md) | Manual of the toy BWR model: physics, interface, where each input comes from, known limits |
| [docs/bwr-toy/user-guide/bwr-toy-user-guide.md](docs/bwr-toy/user-guide/bwr-toy-user-guide.md) | User guide of the toy BWR model: how to build it, score loadings, read the results and check that it is healthy, with code that runs, and the way in from GA code |
| [docs/bwr-toy/programmers-manual/bwr-toy-programmers-manual.md](docs/bwr-toy/programmers-manual/bwr-toy-programmers-manual.md) | Programmer's manual of the toy BWR model: how the package `toybwr` implements each equation and method of the manual, with an equation-to-code map, the tests, the regression lock and how to add a solve method or an optimizer.  The developers wrote it for anyone who will read or change the model's code |
| [docs/reference-optimizer/report.md](docs/reference-optimizer/report.md) | Reference (baseline) GA after Mueterthies et al. for reload and shuffle design on the 240-bundle toy core (`ssga/reference_ga.py`); the proposal is [docs/reference-optimizer/proposal.md](docs/reference-optimizer/proposal.md) |
| [docs/cpga/report.md](docs/cpga/report.md) | Correlated phenotype GA (CPGA): polar-move and fresh-loading genes snapped onto the core and written back, compared with the reference GA (`ssga/cpga.py`); the specification is [docs/cpga/spec.md](docs/cpga/spec.md) |
| [docs/ssga-bwr/report.md](docs/ssga-bwr/report.md) | Sexual-selection GA (SSGA) on the toy BWR: safety terms and cycle energy in the fitness, economics in a separate appeal that steers the elite's mate choice, compared with the reference GA (`ssga/ssga_bwr.py`) |
| [docs/gatool/spec.md](docs/gatool/spec.md) | Specification (revision 2, draft) of `gatool`, one configurable tool that runs and combines the reference GA, CPGA, AFGA, SSGA and SPECPGA on the toy BWR, with parameters, defaults, the compatibility rules and the results to date |
| [gatool/](gatool/) | `gatool` proof of concept (quick-dev verdict: works): one generation loop that runs the reference GA, CPGA, AFGA, SSGA, SPECPGA and their compatible combinations on the 240-, 560- and 764-bundle toy cores (`python -m gatool list`); tests in [tests/gatool/](tests/gatool/) |
| [.quickdev/gatool/bundle/](.quickdev/gatool/bundle/) | Proof-of-concept record for `gatool`: mission, PoC report, check round 1 and the shortcuts register |
| [docs/sexual-selection-ga/research-plan.md](docs/sexual-selection-ga/research-plan.md) | Research plan, with the changes made during the work |
| [docs/literature-review/](docs/literature-review/) | Literature review of sexual-selection GAs (41 references), briefing, slides and narrated video |
| [ssga/](ssga/) | The SSGA, seven baselines (including NSGA-II and feasibility-first ranking) and four test problems. The BWR problems reach the toy BWR model through `ssga.bwr_toy` |
| [toybwr/](toybwr/) | The toy BWR core model, separate from the GA code: the package `toybwr`, its three data files, its tests and its command line (`python -m toybwr`) |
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
python -m pytest toybwr/tests
python -m toybwr --reference
python -c "from ssga import PROBLEMS, run; print(run(PROBLEMS['T1'], 'SSGA', seed=0)[0])"
python -c "from ssga import run; from ssga.bwr_toy import BWR_PROBLEMS; print(run(BWR_PROBLEMS['BWR-cost'], 'SSGA', seed=0)[0])"
python benchmarks/run_reference_ga.py --seed 0
python benchmarks/run_cpga.py --seeds 0 1 2 3 4
python benchmarks/run_ssga.py --seeds 0 1 2 3 4 5 6 7 8 9
```

Section 9 of the report lists the commands that reproduce every table and figure.
