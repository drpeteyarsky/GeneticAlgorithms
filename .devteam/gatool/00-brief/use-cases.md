---
id: UC-001
type: use-cases
author_role: liaison
milestone: M1
version: 1
status: approved
owner: customer
inputs: [BRIEF-001]
visible_to: [team-lead, liaison, architect, beta-tester, test-engineer, qa-reviewer, technical-writer]
---
# Use cases
## UC-001: Run a preset
- User: Pete or a developer.
- Goal: rerun one of the five existing GAs with default settings.
- Starting conditions: the repo installed with requirements.txt.
- Good outcome: one command runs 10 seeds and writes run files and a summary with the model identifier.
- Likely mistakes / edge cases: forgetting --workers; an output folder that already holds other results (E9).
## UC-002: Run a combination on a larger core
- User: Pete.
- Goal: run cp+ss+spe (or any valid combination) on the 560- or 764-bundle core.
- Good outcome: the run starts, warns that the combination has no stored results on that core, and finishes with results.
- Likely mistakes / edge cases: asking for spe without cp (E1).
## UC-003: Change parameters and figures of merit
- User: Pete.
- Goal: change GA sizes, move a figure between fitness and appeal, make PBPR asymmetric, or tighten SS pickiness, from a TOML file or --set.
- Good outcome: the run uses the setting, records it, and warns that it differs from the verified defaults.
- Likely mistakes / edge cases: a parameter for a concept that is off (E6); asymmetric form on a figure with no limit (E11).
## UC-004: Choose the available fuel types for a problem
- User: Pete.
- Goal: restrict the fresh fuel to a subset of the toybwr library (for example only the 4.5 to 4.9 wt% types with Gd).
- Good outcome: both genomes load only the chosen types; results give a count per type.
- Likely mistakes / edge cases: a type name not in the library; a selection without the frozen SPE design.
## UC-005: Compare runs
- User: Pete.
- Goal: put several run folders (or stored results) side by side.
- Good outcome: a table with F_ref, EFPD, cost, PBPR, SDM, per-type counts, the thermal-limit block, Welch t and fitness by generation, and a figure.
- Likely mistakes / edge cases: runs from different model identifiers (refused).
## UC-006: Switch off a heuristic
- User: Pete.
- Goal: run without the checkerboard or the twice-burned periphery.
- Good outcome: valid loadings, a warning that the configuration is unverified.
