---
id: EXT-CPGA-001
type: docs
author_role: liaison
milestone: M2
version: 1
status: approved
owner: team
inputs: []
visible_to: [team-lead, architect, engineer, test-engineer, qa-reviewer, liaison]
---
# CPGA's use of ssga.bwr_toy (reported by the CPGA thread, 2026-12-01 06:02Z; answers F-0025)

Source: CPGA code on branch claude/project-thread-iijlec (PR 10): ssga/cpga.py, ssga/pairlog.py, and everything ssga/reference_ga.py uses (CPGA imports R.Layout, R.fitness_terms and constants).

Directly in cpga.py:
- ToyBWR attributes: n_pos, nodes, mask, types, data["fuel_types"][t]["label"], tp["cost_Musd"], reference_pattern, cand_type, cand_E0, cand_batch (values "fresh"/"once"/"twice").
- Methods: evaluate_loading(T, E0, fresh=FR) and kinf_hot(types, E).

Via reference_ga (Layout, fitness_terms): cand_E0, cand_batch, cand_type, cell, n_cells, n_cand, dE, n_steps, target_E, p_assy, lim["SDM_min"], lim["bundle_power_limit_MWt"], nodes, n_pos, reference_pattern, types.

Data file: ssga/data/bwr_toy_data.json only.

evaluate_loading result keys used: E_target, L_efpd, pbpr, sdm, cost, keff_rod, n_lim, rpf_states.

Input shapes and values:
- evaluate_loading always gets 2D (P, 60) arrays; one loading is passed as (1, 60), never 1D. P up to 75.
- kinf_hot is called once with 1D (60,) arrays (types and EOC exposures of the reference pattern). A check must not reject 1D input to kinf_hot.
- Type indexes are always 0 or 1; fresh bundles have E0 = 0.0; no NaN is passed.
- Per-position arrays contain repeated (type, exposure) pairs (many fresh at 0.0). evaluate_loading must not reject repeated values.
