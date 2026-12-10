# Mission note: gatool, one configurable tool for the GA variants on the toy BWR
## Mission
Pete (2026-12-08): "Now that we have defined the variants: reference, CP, SS, AF, and SPE I would like to make a tool that allows us to configure and run optimizations on the toy BWR with of these GAs.  I'd like the parameters of the GAs to be configurable (but with defaults), things like the number of individuals, number of generations, mutation rate, etc.  For the spec though, I would also like the ability to combine these concepts when they are compatible.  For instance, I'd like to consider a combination of CP, SS, and SPE all together. ... I know not all combinations will work, so be cognizant.  I'd like parameters to be configurable.  I'd like defaults for those parameters.  Documentation should compile results from our testing for verification purposes and to demonstrate performance at least for specific parameter value sets. Once the spec is complete, let's run this through quick-dev and then the lean/fast-track dev-team."

The approved spec is docs/gatool/spec.md, revision 2 (copied to data/spec.md). Its Section 13, item 2, defines the quick-dev scope.

## My interpretation
The core function is one package, `gatool`, with a command line, that runs any of the 12 valid combinations of the four concepts (genome ref/cp, fitness form linear/af, mating roulette/ss, schedule single/spe) on the 240-, 560- and 764-bundle toy cores through one generation loop, with every parameter of spec Section 5 configurable and defaulted, and that rejects incompatible configurations before running. The core assumption this run tests: one loop with plug-in components can stand in for the five separate modules without changing their results beyond the seed-to-seed scatter, and the combinations (Pete's cp+ss+spe in particular) run correctly on every core.

The prototype lives in bundle/src/ as a new package `gatool` beside copies of the repo's `ssga` and `toybwr` packages. Additive changes to the `ssga` copies are allowed only if their defaults leave results unchanged (spec Section 2.2). `toybwr` is copied unchanged. Full documentation (user guide, programmer's manual, verification report) and the 560/764 10-seed runs are dev-team work, not this run.

## Success test
### Core items
- S1: Every valid combination (spec Table 2, rows 1 to 12) runs through the `gatool` command line with a short configuration (population 10, 3 generations, 2 cycles; SPE debut at generation 2) on each of the 240-, 560- and 764-bundle cores, and each run file records the resolved configuration and that core's toy model identifier.
- S2: Each of the five presets (reference, cpga, afga, ssga, specpga), run through `gatool` at default parameters on the 240-bundle core with the stored seeds (10 seeds; 5 for afga), matches the stored results: Welch |t| < 2.1 on the mean of each of F_ref, EFPD, cost, PBPR and SDM of the reported designs. A figure that fails may be rerun with 10 more seeds (seeds 10 to 19) before it counts as failed.
- S3: The validation rejects each error condition E1 to E12 of spec Section 7.2 before any run, with exit code 2 and every error listed, and issues each warning W1 to W5 (printed and stored in the run file).
- S4: The configuration reaches the components the spec says it does: (a) changing a figure-of-merit weight, role or form changes the selection fitness or the appeal and leaves F_ref unchanged; (b) each heuristic switch changes the region map on both genomes and the runs still give valid loadings; (c) an SPE schedule with the fresh slice first runs; (d) ss.top_k_elite and ss.top_k_final act separately; (e) the default seed list is 10 seeds.
- S5: With a synthetic data file that adds a third fuel type (made from the 240-core file), every valid combination runs the short configuration and reports one fresh count per fuel type.
- S6: Pete's combination cp+ss+spe runs 10 seeds at default parameters on the 240-bundle core, and `gatool compare` puts it beside the stored reference GA, CPGA, SSGA and SPECPGA results in a table with the thermal-limit block (designs over the PBPR limit, max PBPR, mean F_ref within the limit); `compare` refuses runs with different model identifiers.
### Secondary items
- S7: The repo's existing tests still pass against the modified `ssga` copies.
- S8: The same seed gives the same result with 1 and 4 workers.
- S9: For an SPE schedule with the fresh slice first, the prototype reports how many decoder repairs the shared and zero frozen shuffles trigger.
## Inputs and data
- `/home/user/GeneticAlgorithms/docs/gatool/spec.md` — sha256 063d9eeee540d27fd3cf40dd937c98870a3bb55866df185827af547fd795f13e
- `/home/user/GeneticAlgorithms/toybwr/data/bwr_toy_data.json` — sha256 530c46d629ed0fb5ed09cc49cb40c28d5627fc79faea9a04c0f4d4a2899d99e1
- `/home/user/GeneticAlgorithms/toybwr/data/bwr_toy_data_560.json` — sha256 e11bc0d0722293d766f48961b811eb82b29732f698e0bbf7738c1007e954ae4f
- `/home/user/GeneticAlgorithms/toybwr/data/bwr_toy_data_764.json` — sha256 a6c5b21100a5599ea9d204611722835b8d6fa6c037fda88b42d3a2022e722b50
- `/home/user/GeneticAlgorithms/results/ssga-bwr/reference-ga/multiseed_summary.json` — sha256 28accfbae6c1e65e38c5c362e98eead69b4d07ce4c40a94e5ba522ac60c52d16
- `/home/user/GeneticAlgorithms/results/cpga/multiseed_summary.json` — sha256 999f508229d0c4da07c6614c8ba88d94a6d5c2e37fc1e786bb298c4d5338d846
- `/home/user/GeneticAlgorithms/results/specpga/cpga-seeds5-9/multiseed_summary.json` — sha256 eaebbc757caa5050f88921213c89aec2c76762100c592f5090c83fd68e3e0673
- `/home/user/GeneticAlgorithms/results/afga/multiseed_summary.json` — sha256 07a5406ebe0d62994a1ea20181beb8b3773be75f17eef5f746e9a1ba7f1dd6fa
- `/home/user/GeneticAlgorithms/results/ssga-bwr/multiseed_summary.json` — sha256 26057d1cc0754179bc16dddd2bf4415b74cad7113a4039897c6059e4db8d42fd
- `/home/user/GeneticAlgorithms/results/specpga/multiseed_summary.json` — sha256 052f675ef096930e1b6fb8667cfb494c1f9af8ac68b41a6fd519e0e8dce2cd01
- `/home/user/GeneticAlgorithms/toybwr/model.py` — sha256 70d0b28cf546132fa367368c10370dee286cea1e5ca94ee53c33ee0a66dd0f4e
- `/home/user/GeneticAlgorithms/ssga/reference_ga.py` — sha256 66ce6355d7e4657a825e9bea68d5365b97d3a8c2564de566706b0af1d429ee68
- `/home/user/GeneticAlgorithms/ssga/cpga.py` — sha256 9402b50f3f151a30f8ea3a5b9a04a5bc85e50703b82d084c2a56e30927a85339
- `/home/user/GeneticAlgorithms/ssga/afga.py` — sha256 788251f84209e3ff7caf91f9c77eda4fdbd71ae5cfa54d57b323ebb06ce07d3c
- `/home/user/GeneticAlgorithms/ssga/ssga_bwr.py` — sha256 e2f4d061c864df2663221f478c3bc9c8c1f8749fc90e52928d47e1d1a1601392
- `/home/user/GeneticAlgorithms/ssga/specpga.py` — sha256 691221478efc3be10cbb1856ae8e308891e6140978c782a4e4ebe84c84faebe9
## Constraints
- Python 3.13 and numpy, matplotlib, pytest as already used in the repo; no new packages.
- `toybwr` is used, never changed.
- The variant modules' behaviour at default arguments must not change.
- Long runs run here in the cloud (Pete's choice).
## Gate check
| # | Condition | Met? | Note |
|---|---|---|---|
| 1 | Success test concrete enough for someone else to check | met | Each item names commands, files and numeric pass conditions |
| 2 | Needed inputs given, or made-up data does not change the answer | met | Repo data and stored results; the 3-type data file is made up only to test generality |
| 3 | One sensible reading, or all readings give the same prototype | met | The approved spec fixes the design |
| 4 | No real external action whose mock would change the answer | met | None |
## Changes
| Date | Change | User's words | Effect |
|---|---|---|---|
