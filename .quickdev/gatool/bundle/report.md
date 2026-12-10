# PoC report: gatool, one configurable tool for the GA variants on the toy BWR
## Question
Can one configurable tool run the reference, CP, AF, SS and SPE GAs, and their compatible combinations (for example CP + SS + SPE), on the 240-, 560- and 764-bundle toy BWR cores, with every parameter configurable and defaulted, incompatible configurations rejected, and the five existing variants' results reproduced within the seed-to-seed scatter? (Pete, 2026-12-08; spec docs/gatool/spec.md revision 2.)
## Verdict
works
Source: check/round-1/check-log.txt
Downgrade: none
By the fixed rule: every core item (S1 to S6) passed every one of its checks, and the rerun from the README alone needed no unlisted step, so the verdict is "works".
## Evidence
### Builder
I built the package `gatool` in `src/gatool/`, beside copies of the repo's `ssga/` and `toybwr/` in `src/`.  It has one generation loop (`loop.py`) with four plug-ins: the genome (reference or CP, `genomes.py`, which wrap the existing module code), the fitness (one figures-of-merit table that gives the selection fitness, the SS appeal and F_ref with per-core normalizations, `fom.py`), the mating (roulette or the SSGA's mate choice) and the schedule (one stage or SPE stages with debuts; with SS both elites are kept at a debut).  `settings.py` holds every parameter of spec Section 5 with its default, the presets, the token rules of Table 5, and the validation of Section 7 (E1 to E12, W1 to W5, all listed at once, exit code 2).  The command line has `list`, `check`, `run` and `compare`; `compare` reads gatool runs and the stored module runs and follows the form of the stored SPECPGA comparison.  The `ssga` copies got additive changes only (heuristic switches, fuel descriptors and operator settings on the CP layout, an optional fitness for the CP evaluator, a fresh count per type); `evidence/ssga_changes.diff` shows them.  The loop draws random numbers in the same order as each module, so the presets reproduce the modules' runs.

What I ran and what it showed (logs in `evidence/`):
- `bash src/run_long.sh` (29 min 54 s on 4 workers, `evidence/long_run.log`): the five presets on the 240 core with the stored seeds reproduce the stored results bit for bit, every seed: Welch t = 0.00 on F_ref, EFPD, cost, PBPR and SDM for reference, cpga, afga, ssga and specpga, and the mean best F_ref at generations 10, 25, 50 and 75 matches (`out/preset_match.txt`).  No extra seeds were needed.
- Pete's cp+ss+spe, 10 seeds at default parameters on the 240 core (`out/long/cp+ss+spe/`), compared with the stored reference GA, CPGA, SSGA and SPECPGA in `out/long/compare/comparison.txt`: reported-design F_ref 799.884 +- 2.412, EFPD 830 +- 52, cost 28.34 M$, 3.42 M$ per 100 EFPD (the lowest of the five); 5 of 10 designs over the PBPR limit, max PBPR 1.265, mean F_ref within the limit 801.167 (the highest of the five).  Two seeds (4 and 5) stalled near F_ref 797.4 and their SS-reported designs have PBPR 1.26, which makes the scatter large; Welch t against SPECPGA is +0.22 on F_ref.  The fittest (hall-of-fame) designs average 800.330 +- 1.579.
- `calcs/short_runs.py` (24 s, `evidence/short_runs.log`): all 12 valid combinations ran the short configuration through the command line on the 240, 560 and 764 cores and on the three-type file, 48 of 48 passed: each run file holds the full resolved configuration and that core's model identifier, the reported and fittest loadings are valid, and the fresh count has one entry per type (A, B, C on the three-type file).
- Tests (`evidence/tests.log`, 88 s): the repo's six GA test files, unchanged, pass against the modified `ssga` copy (98 passed), and the gatool tests pass (71 passed, 3 skipped by design): one test per error and warning, the CLI exit code 2 with every error listed, warnings stored in the run file; a weight, role or form change moves the selection fitness or the appeal and leaves F_ref unchanged; each heuristic switch changes the region map only where it names on both genomes and all three cores, with valid loadings; an SPE schedule with the fresh slice first runs (shared and zero); ss.top_k_elite and ss.top_k_final act separately; the default seed list is 0 to 9; the same seeds give identical run files with 1 and 4 workers.
- `calcs/frozen_move_repairs.py` (`evidence/frozen_move_repairs.log`): with the fresh slice first, the zero frozen shuffle triggers far more decoder repairs than the shared one at the first decode: 56 vs 16 equilibrium repairs per map on the 240 core, 161 vs 44 on the 560, 237 vs 59 on the 764, mostly loop cuts (every bundle aims at its own location, a one-location loop).  The shared shuffle costs about what the as-built move-first slice costs (14, 44, 63).
- Bad input (`evidence/bad-input/log.txt`): 19 malformed inputs (missing or malformed TOML, unknown section, wrong type, out-of-range values, bad seeds, unknown variant and core, missing, empty and inconsistent data files, a type with no descriptors, missing, empty and corrupt compare folders, mixed model identifiers) all end with exit code 2 and a message.

Findings for the Lead: matplotlib is not installed here, so `compare` writes no figure (the table has the data).  With the twice-burned periphery off, about 5% of random reference-genome batch maps need more burned bundles than the cycle-1 inventory has (106 of 2000 on the 240 core, up to 30 once-burned vs 24 in stock; `evidence/batch_map_rule_check.txt`), and cycle 1 then fails; I added a repair rule for that case only, which the spec does not state.

Core assumption false? no.  One loop with plug-in components reproduces all five modules exactly (not just within the scatter), and every combination, cp+ss+spe included, runs and gives valid loadings on all three cores and on a three-type library.
### Checker (independent)
| Check id | Success-test item or constraint | Core, secondary or constraint | Pass condition | Observed | Pass/fail |
|---|---|---|---|---|---|
| C1a | S1 | core | 12 valid combinations x 240/560/764, short configuration, through the CLI: all exit 0 with a run file | 36 of 36 | pass |
| C1b | S1 | core | each run file holds the resolved configuration and that core's model identifier (computed by me) | 36 of 36; three distinct identifiers | pass |
| C2a | S2 | core | Welch \|t\| < 2.1 on F_ref, EFPD, cost, PBPR, SDM per preset vs the stored originals, same seeds | t = 0.000 on all 25 figures; seeds match (10; 5 for afga) | pass |
| C2b | S2 | core | rerun's preset match ends "every preset passes" | all five PASS | pass |
| C3a | S3 | core | E1 to E12 each: exit 2, code listed, no run file | all 12 (E12 two ways); E9 left the folder unchanged | pass |
| C3b | S3 | core | several errors at once all listed, exit 2 | E2, E3, E7 listed, exit 2 | pass |
| C3c | S3 | core | W1 to W5 each printed and stored in the run file, exit 0 | all five | pass |
| C4a | S4(a) | core | weight / form change moves selection F, role change moves the appeal, F_ref unchanged | yes for eoc.w=2, sdm asym, eoc to appeal (first SDM invocation moved nothing: SDM term 0 for all genomes; adaptation logged) | pass |
| C4b | S4(b) | core | checkerboard / periphery off change the region map on both genomes; loadings valid | 16 and 12 of 60 entries change on ref and cp; all valid | pass |
| C4c | S4(c) | core | SPE with the fresh slice first runs (shared, zero) | both run; stages 0,0,1,1; valid | pass |
| C4d | S4(d) | core | top_k_final alone leaves history, reports fittest; top_k_elite alone changes history | as required | pass |
| C4e | S4(e) | core | default seeds are 10 (0 to 9) | CLI and Python both [0..9] | pass |
| C5a | S5 | core | my own three-type file: 12 combinations run, counts for A, B, C | 12 of 12 | pass |
| C5b | S5 | core | README short runs on the Builder's three-type file | passed 48 of 48 | pass |
| C6a | S6 | core | cp+ss+spe seeds 0 to 9 at defaults | 10 of 10 at defaults | pass |
| C6b | S6 | core | compare table has the five rows and thermal-limit block; values agree with my recomputation | all five agree (cp+ss+spe 5 of 10 over, max 1.265, within 801.167) | pass |
| C6c | S6 | core | compare refuses different model identifiers | exit 2 with a model-identifier message, twice | pass |
| C7a | S7 | secondary | repo GA tests pass against src/ssga; copies identical to repo tests | 98 passed; identical | pass |
| C8a | S8 | secondary | same seeds give identical run files with 1 and 4 workers | 8 of 8 identical | pass |
| C9a | S9 | secondary | repair counts reported for shared and zero | 240: 16 vs 56; 560: 44.3 vs 161; 764: 59.2 vs 237 | pass |
| K1 | Python 3.13, numpy/matplotlib/pytest only | constraint | version and imports | 3.13.18; no other third-party import | pass |
| K2 | toybwr unchanged | constraint | src/toybwr equals repo toybwr; model.py hash | identical; hash unchanged | pass |
| K3 | module behaviour at defaults unchanged | constraint | C2a and C7a pass | both pass | pass |
| K4 | long runs here | constraint | long run ran in this session | yes | pass |
Reran from README alone? yes; steps I needed that the README does not give: none (I ran the long command in the background, as the README suggests).
Unlisted shortcuts: (1) the history's feasibility count uses a fixed f_k < 1e-3 criterion (src/gatool/loop.py); (2) the compare command's stored-run reader assumes types A and B (src/gatool/compare.py); both added to README section 4.
Uncheckable items: none.
User originals unchanged? yes (16 of 16 hashes equal mission.md).
Other things I noticed (not counted): `gatool run` prints each warning twice; my rerun's long run took about 34 minutes (19:58 to 20:32 UTC) with the quick checks running beside it.
## Shortcuts and limitations
README §4 is the full register; in short:
- Hard-coded values: every default equals the existing module's constant; the PBPR limit 1.0 is fixed in code; the feasibility count in the history uses a fixed f_k < 1e-3 criterion (added by the Checker); the compare table's generation columns are fixed.
- Single case: only the 240 core has stored results, so only there were the presets checked against stored runs; the 560 and 764 cores and the three-type data file got short runs only (population 10, 3 generations, 2 cycles); cp+ss+spe ran 10 seeds on the 240 core only.
- Error handling: every malformed input I tried exits 2 with a message, but messages are generic for unreadable files, a worker crash would end with a traceback, and the loading-validity check covers only the batch counts and the region rules.
- Made-up data: the three-type data file adds a type C halfway between A and B, only to test that nothing assumes two types.
- Mocks: none.
- Generality: each fuel type has exactly two descriptors (u235_wt, n_gd), read from the tool's own table, not the data file; compare's reader of stored module runs assumes types A and B (added by the Checker); ga.n_elite > 1, spe.debut_parent = both, spe.debut_mode = random and cp.mutation = gaussian were never run at length.
- Additive changes to the ssga copies, including a new batch-map repair rule that fires only when the twice-burned periphery is off (about 5% of random reference-genome maps otherwise need more burned bundles than the cycle-1 inventory holds). The spec does not state this rule.
- No matplotlib here, so compare writes the table but no figure. `gatool run` prints each warning twice.
- Toy model 2.1.0 (the fuel-type library, another thread) is not yet on main; the tool has not been run against it.

## Next step
Promote to dev-team (lean/fast track), as Pete planned. Dev-team must: port the bundle into the repo; read fuel descriptors from the data file and take a per-problem list of available fresh types (toybwr 2.1.0); make the fresh-design gene n-dimensional; run every valid combination for 10 seeds on every core; write the user guide, the programmer's manual and the verification and performance report in Pete's voice.
What to try instead: not needed; the verdict is "works".
