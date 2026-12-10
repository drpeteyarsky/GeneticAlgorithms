---
id: REV-M7-docstrings
type: review
author_role: qa-reviewer
milestone: M7
version: 1
status: draft
owner: team
inputs: [F-0256 (item 2), REV-M4.1, REV-M4.2a, REV-M4.2b, REV-M4.3a, REV-M4.3b, REV-M4.4, REV-M4.5a, REV-M4.6 (House standards sections), B0.2 house standard 3, gatool/*.py and ssga/reference_ga.py, ssga/cpga.py, ssga/specpga.py, benchmarks/gatool_matrix.py at 73bf5bc (read only, detached worktree)]
visible_to: [team-lead, liaison, qa-reviewer, engineer, release-manager]
---
# QA review REV-M7-docstrings of the product code docstrings at 73bf5bc
Verdict: pass with fixes

## Summary (first person)
I checked the docstrings of the delivered product code at commit 73bf5bc for F-0256 item 2. I worked in my own detached worktree outside the repository tree, changed no repository file and committed nothing. I removed the worktree when I was done.

The scope is every `.py` file under `gatool/` (10 files), `ssga/reference_ga.py`, `ssga/cpga.py`, `ssga/specpga.py` and `benchmarks/gatool_matrix.py`. Tests are out of scope.

- **Presence.** My `ast` script (below) counts 197 items: 14 modules, and 183 classes and functions, methods, private and nested ones included. 195 have a docstring. Two nested helpers have none: `validate.chk` (`gatool/settings.py:455`) and `blend_open.mix` (`ssga/specpga.py:73`). I raise F-0257 for them.
- **Completeness.** I read all 14 module docstrings, all 144 public classes and functions (constructors included) and 22 of the 39 private or nested ones against house standard 3. Every module docstring is complete. Of the 144 public items, 117 are complete and 27 are incomplete. Of the 22 private items, 21 are complete and 1 is incomplete. The gaps are mostly short docstrings that do not name every parameter, or do not say that the function raises an error that its body raises. I raise F-0258 for the 28 incomplete docstrings.
- No docstring I read is wrong about what the code does. The gaps are omissions.

The verdict is **pass with fixes**: every item but two has a docstring, and 28 of those I read are incomplete. The fixes are docstring text only. Product code stays at 73bf5bc for this release, so the Team Lead may defer both findings to a later code change.

## How I counted (rerunnable)
I ran the script below with `python3 -I docstring_count.py <worktree root>` on a checkout of 73bf5bc. It prints one line per item (`file:line kind name yes|NO`) and then the counts per file. "Item" means the module itself plus every `class`, `def` and `async def` at any depth, including methods, private names and functions nested inside functions or inside `if`/`try` blocks. Lambdas are not counted. A docstring is present when `ast.get_docstring` returns one.

```python
"""List every module, class and function in scope and whether it has a docstring.

Usage: python3 -I docstring_count.py <worktree root>
Prints one line per item (file:line kind qualified-name yes|NO), then counts per file.
"""
import ast, pathlib, sys

root = pathlib.Path(sys.argv[1])
files = sorted(root.glob("gatool/**/*.py")) + [
    root / "ssga/reference_ga.py", root / "ssga/cpga.py",
    root / "ssga/specpga.py", root / "benchmarks/gatool_matrix.py"]

def walk(node, prefix, out):
    """Collect (line, kind, name, has_docstring) for classes and functions, nested included."""
    for child in ast.iter_child_nodes(node):
        if isinstance(child, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            kind = "class" if isinstance(child, ast.ClassDef) else "def"
            name = prefix + child.name
            out.append((child.lineno, kind, name, ast.get_docstring(child) is not None))
            walk(child, name + ".", out)
        else:
            walk(child, prefix, out)  # defs inside if/try/with blocks

totals = [0, 0]
for f in files:
    tree = ast.parse(f.read_text(), str(f))
    rel = f.relative_to(root)
    items = [(1, "module", str(rel), ast.get_docstring(tree) is not None)]
    walk(tree, "", items)
    for line, kind, name, ok in items:
        print(f"{rel}:{line} {kind} {name} {'yes' if ok else 'NO'}")
    n, d = len(items), sum(i[3] for i in items)
    totals[0] += n; totals[1] += d
    print(f"== {rel}: {n} items, {d} with docstring, {n - d} without")
print(f"== TOTAL: {totals[0]} items, {totals[1]} with docstring, {totals[0] - totals[1]} without")
```

Counts per file at 73bf5bc (each module counts as one item):

| File | Items | With docstring | Without |
|---|---|---|---|
| gatool/__init__.py | 1 | 1 | 0 |
| gatool/__main__.py | 1 | 1 | 0 |
| gatool/cli.py | 9 | 9 | 0 |
| gatool/compare.py | 12 | 12 | 0 |
| gatool/fom.py | 10 | 10 | 0 |
| gatool/fuel.py | 11 | 11 | 0 |
| gatool/genomes.py | 30 | 30 | 0 |
| gatool/loop.py | 6 | 6 | 0 |
| gatool/runner.py | 14 | 14 | 0 |
| gatool/settings.py | 25 | 24 | 1 (`validate.chk`, line 455) |
| ssga/reference_ga.py | 29 | 29 | 0 |
| ssga/cpga.py | 31 | 31 | 0 |
| ssga/specpga.py | 10 | 9 | 1 (`blend_open.mix`, line 73) |
| benchmarks/gatool_matrix.py | 8 | 8 | 0 |
| **Total** | **197** | **195** | **2** |

## Spec compliance
The spec for this check is house standard 3. A docstring covers what the item does, its parameters, its return value, the errors it raises and its assumptions. I applied it as follows, so that someone else reaches the same marks:

- **Public** means a module-level class or function, or a method of a public class, whose name does not start with `_`. Constructors (`__init__`) of public classes count as public. Functions nested inside functions are private.
- **Parameters.** Each parameter must be named or plainly described. I did not require a description for the parameters that every function of a module shares with one meaning: `self`, `lay` (reference GA layout), `cl` (CPGA layout), `rng` (numpy Generator), `m` (ToyBWR), `g`, `ga`, `gb` (genomes). Keyword options are covered when the docstring explains them in prose; an Args section is not required.
- **Return value.** Stated, or plainly none (a procedure that only prints or writes).
- **Errors.** Required when the function's own body raises (`raise`), or when a documented caller relies on catching an error from it. A function whose body raises nothing and whose docstring is silent counts as "raises nothing".
- **Assumptions.** I mark a gap only where I found a concrete case the docstring leaves unstated.
- **Interface methods.** The methods of `RefGenome` and `CPGenome` that implement the interface listed in the `gatool/genomes.py` module docstring (`init_population`, `crossover`, `mutate`, `debut`, `key`, `evaluate`, `report`) may take their parameters and return values from that list.
- **Modules.** A module docstring must say what the module is for and, where it has a command line or a Python interface, how to use it.

### Module docstrings (14, all complete)
All 14 say what the module is for. `gatool/__init__.py`, `gatool/cli.py` and `benchmarks/gatool_matrix.py` also give usage and exit codes. `gatool/fuel.py` and `gatool/genomes.py` define their terms. `gatool/__main__.py` is one line and names the command line it starts; that is enough for a two-line entry module.

### Public classes and functions (144 read: 117 complete, 27 incomplete)

| Location (file:line) | Name | Mark |
|---|---|---|
| gatool/cli.py:21 | `parse_seeds` | incomplete: parameter `text` not named; does not say it raises ValueError for a bad seed list |
| gatool/cli.py:37 | `user_config` | incomplete: does not say it raises ValueError (from `load_toml`, `parse_seeds` or `parse_set`), which `cmd_check` and `cmd_run` catch |
| gatool/cli.py:67 | `print_errors` | complete |
| gatool/cli.py:75 | `cmd_list` | incomplete: return value (exit code 0) not stated; parameter `a` not described |
| gatool/cli.py:88 | `cmd_check` | incomplete: return value (exit code 0, or 2 on a configuration or input error) not stated; parameter `a` not described |
| gatool/cli.py:121 | `cmd_run` | incomplete: return value (exit code 0, 1 or 2) not stated; parameter `a` not described |
| gatool/cli.py:135 | `cmd_compare` | incomplete: return value (exit code 0 or 2) not stated; parameter `a` not described |
| gatool/cli.py:149 | `main` | incomplete: parameter `argv` not described (None means sys.argv); argparse's SystemExit on a bad command line not stated |
| gatool/compare.py:23 | `generation_columns` | complete |
| gatool/compare.py:41 | `by_type_counts` | complete |
| gatool/compare.py:67 | `CompareError` | complete |
| gatool/compare.py:151 | `load` | complete |
| gatool/compare.py:175 | `welch` | incomplete: return value when the standard error is 0 (0.0 or inf) not stated; assumption of at least 2 values per sample not stated |
| gatool/compare.py:189 | `compare` | complete |
| gatool/fom.py:25 | `extrapolated` | complete |
| gatool/fom.py:44 | `window` | complete |
| gatool/fom.py:61 | `norms` | incomplete: parameter `m` not described; does not say it fails when m has no reference pattern (as `make_fitness` notes) |
| gatool/fom.py:73 | `lam` | complete |
| gatool/fom.py:79 | `figure_values` | incomplete: parameters `cost_ref` and `target` not described (units, source `norms`); no errors line |
| gatool/fom.py:97 | `term` | incomplete: parameters `name` and `fig` not described; no errors line |
| gatool/fom.py:136 | `make_fitness` | complete |
| gatool/fuel.py:56 | `file_types` | complete |
| gatool/fuel.py:77 | `check_selection` | complete |
| gatool/fuel.py:112 | `build_models` | complete |
| gatool/fuel.py:136 | `fresh_types_in_file_order` | complete |
| gatool/fuel.py:206 | `pickable` | complete |
| gatool/fuel.py:223 | `resolve_fuel` | complete |
| gatool/genomes.py:30 | `RefGenome` | complete |
| gatool/genomes.py:35 | `RefGenome.__init__` | complete |
| gatool/genomes.py:57 | `RefGenome.open_groups` | complete |
| gatool/genomes.py:61 | `RefGenome.init_population` | complete |
| gatool/genomes.py:65 | `RefGenome.crossover` | complete |
| gatool/genomes.py:69 | `RefGenome.mutate` | complete |
| gatool/genomes.py:73 | `RefGenome.copy` | complete |
| gatool/genomes.py:77 | `RefGenome.key` | complete |
| gatool/genomes.py:81 | `RefGenome.evaluate` | complete |
| gatool/genomes.py:86 | `RefGenome.n_eval` | complete |
| gatool/genomes.py:90 | `RefGenome.report` | complete |
| gatool/genomes.py:103 | `CPGenome` | complete |
| gatool/genomes.py:110 | `CPGenome.__init__` | complete |
| gatool/genomes.py:146 | `CPGenome.open_groups` | complete |
| gatool/genomes.py:154 | `CPGenome.init_population` | complete |
| gatool/genomes.py:182 | `CPGenome.crossover` | complete |
| gatool/genomes.py:188 | `CPGenome.mutate` | complete |
| gatool/genomes.py:196 | `CPGenome.debut` | incomplete: parameter `mode` not described (absent from the module's interface table too) |
| gatool/genomes.py:200 | `CPGenome.copy` | complete |
| gatool/genomes.py:204 | `CPGenome.key` | complete |
| gatool/genomes.py:208 | `CPGenome.evaluate` | complete |
| gatool/genomes.py:213 | `CPGenome.n_eval` | complete |
| gatool/genomes.py:217 | `CPGenome.genome_record` | complete |
| gatool/genomes.py:226 | `CPGenome.report` | complete |
| gatool/genomes.py:252 | `check_ref` | complete |
| gatool/genomes.py:281 | `check_cp` | complete |
| gatool/genomes.py:323 | `repair_counts` | incomplete: return value not described (a dict of n_poor, n_offcore, n_rep_*, n_r2_fill, n_fallback and total) |
| gatool/loop.py:21 | `roulette_pick` | incomplete: parameters `P` and `w` not described |
| gatool/loop.py:27 | `ss_pick` | incomplete: parameters `P`, `w`, `A`, `elite` and `ss` not described |
| gatool/loop.py:39 | `run_seed` | incomplete: parameters `cfg`, `seed` and `verbose` not described; no errors line |
| gatool/runner.py:38 | `prepare` | complete |
| gatool/runner.py:51 | `git_commit` | complete |
| gatool/runner.py:239 | `out_tokens` | complete |
| gatool/runner.py:245 | `run` | complete |
| gatool/runner.py:340 | `write_summary` | complete |
| gatool/settings.py:55 | `verified_240` | complete |
| gatool/settings.py:160 | `ConfigError` | complete |
| gatool/settings.py:163 | `ConfigError.__init__` | complete |
| gatool/settings.py:172 | `parse_variant` | complete |
| gatool/settings.py:186 | `variant_name` | complete |
| gatool/settings.py:191 | `all_combinations` | complete |
| gatool/settings.py:214 | `load_toml` | complete |
| gatool/settings.py:229 | `parse_set` | incomplete: does not say it raises ValueError when the item has no '=' |
| gatool/settings.py:242 | `set_path` | complete |
| gatool/settings.py:249 | `merge` | complete |
| gatool/settings.py:260 | `flatten` | incomplete: parameter `prefix` not described |
| gatool/settings.py:271 | `config` | complete |
| gatool/settings.py:289 | `variant_defaults` | complete |
| gatool/settings.py:304 | `resolve` | complete |
| gatool/settings.py:341 | `effective_tokens` | incomplete: parameter `info` not described; return type (tuple in TOKENS order) not stated |
| gatool/settings.py:349 | `config_hash` | complete |
| gatool/settings.py:361 | `data_path` | complete |
| gatool/settings.py:369 | `default_out` | complete |
| gatool/settings.py:389 | `validate` | complete |
| gatool/settings.py:676 | `seed_state` | complete |
| ssga/reference_ga.py:67 | `Layout` | complete |
| ssga/reference_ga.py:78 | `Layout.__init__` | complete |
| ssga/reference_ga.py:134 | `Genome` | complete |
| ssga/reference_ga.py:139 | `Genome.__init__` | complete |
| ssga/reference_ga.py:146 | `Genome.key` | complete |
| ssga/reference_ga.py:150 | `Genome.copy` | complete |
| ssga/reference_ga.py:154 | `Genome.as_dict` | complete |
| ssga/reference_ga.py:160 | `random_genome` | complete |
| ssga/reference_ga.py:166 | `nominal_batch` | complete |
| ssga/reference_ga.py:173 | `is_valid` | complete |
| ssga/reference_ga.py:184 | `to_pv` | complete |
| ssga/reference_ga.py:201 | `from_pv` | complete |
| ssga/reference_ga.py:242 | `fixed_batch_map` | complete |
| ssga/reference_ga.py:281 | `decode_cycle` | complete |
| ssga/reference_ga.py:316 | `fitness_terms` | complete |
| ssga/reference_ga.py:342 | `evaluate_population` | complete |
| ssga/reference_ga.py:425 | `reference_genome` | incomplete: does not say it raises ValueError when the reference pattern does not respect the fixed regions |
| ssga/reference_ga.py:451 | `region_crossover` | complete |
| ssga/reference_ga.py:467 | `two_point_crossover` | complete |
| ssga/reference_ga.py:475 | `crossover` | complete |
| ssga/reference_ga.py:488 | `mutate` | complete |
| ssga/reference_ga.py:529 | `Evaluator` | complete |
| ssga/reference_ga.py:533 | `Evaluator.__init__` | complete |
| ssga/reference_ga.py:555 | `run` | incomplete: parameters `seed`, `pop_size`, `n_hof`, `n_cycles`, `model` and `verbose` not described |
| ssga/cpga.py:72 | `CLayout` | complete |
| ssga/cpga.py:93 | `CLayout.__init__` | incomplete: Raises section omits KeyError when `design` lacks a fresh type of the problem (line 136) |
| ssga/cpga.py:176 | `CLayout.inside` | complete |
| ssga/cpga.py:183 | `fold` | complete |
| ssga/cpga.py:202 | `snap_design` | complete |
| ssga/cpga.py:216 | `Genome` | complete |
| ssga/cpga.py:222 | `Genome.__init__` | complete |
| ssga/cpga.py:229 | `Genome.copy` | complete |
| ssga/cpga.py:235 | `Genome.key` | complete |
| ssga/cpga.py:239 | `Genome.as_dict` | complete |
| ssga/cpga.py:244 | `fresh_draw` | complete |
| ssga/cpga.py:262 | `random_genome` | complete |
| ssga/cpga.py:291 | `decode` | incomplete: does not say it raises RuntimeError when the equilibrium repair does not converge (line 425); parameter `trace` not described |
| ssga/cpga.py:442 | `write_back` | complete |
| ssga/cpga.py:460 | `express` | complete |
| ssga/cpga.py:488 | `phenotype` | complete |
| ssga/cpga.py:496 | `adjacent_once_pairs` | complete |
| ssga/cpga.py:506 | `blend` | complete |
| ssga/cpga.py:519 | `mutable_parts` | complete |
| ssga/cpga.py:531 | `mutate` | complete |
| ssga/cpga.py:570 | `mutate_never_silent` | complete |
| ssga/cpga.py:592 | `evaluate_population` | incomplete: does not say it raises ValueError when n_cycles < 2 (line 609) |
| ssga/cpga.py:677 | `Evaluator` | complete |
| ssga/cpga.py:682 | `Evaluator.__init__` | complete |
| ssga/cpga.py:706 | `run` | incomplete: does not say it raises ValueError for an unknown `mutation` (line 723); parameters `seed`, `pop_size`, `n_hof`, `n_cycles`, `model`, `verbose` and `cl` not described |
| ssga/specpga.py:37 | `check_schedule` | complete |
| ssga/specpga.py:57 | `default_genome` | complete |
| ssga/specpga.py:66 | `blend_open` | complete |
| ssga/specpga.py:84 | `open_parts` | complete |
| ssga/specpga.py:96 | `mutate_open` | complete |
| ssga/specpga.py:111 | `debut_genome` | complete |
| ssga/specpga.py:141 | `run` | incomplete: does not say it raises ValueError for an unknown `design` or `debut_mode` (lines 152, 154), or from check_schedule; parameters `stages`, `debuts`, `design`, `dmax`, `debut_mode`, `hook`, `cl`, `model` and `verbose` not described |
| benchmarks/gatool_matrix.py:51 | `block_configs` | complete |
| benchmarks/gatool_matrix.py:72 | `out_dir` | complete |
| benchmarks/gatool_matrix.py:77 | `missing_seeds` | complete |
| benchmarks/gatool_matrix.py:87 | `run_waves` | complete |
| benchmarks/gatool_matrix.py:125 | `run_wave` | complete |
| benchmarks/gatool_matrix.py:140 | `main` | incomplete: parameter `argv` not described |

### Private and nested items (22 of 39 read: 21 complete, 1 incomplete)

| Location (file:line) | Name | Mark |
|---|---|---|
| gatool/compare.py:71 | `_read` | complete |
| gatool/compare.py:83 | `_field_error` | complete |
| gatool/compare.py:96 | `_load_folder` | complete |
| gatool/fom.py:125 | `_sum` | complete |
| gatool/fom.py:155 | `make_fitness.fitness` | complete |
| gatool/fuel.py:156 | `_value` | complete |
| gatool/fuel.py:200 | `_rows` | complete |
| gatool/genomes.py:246 | `_fresh_type_ids` | complete |
| gatool/loop.py:67 | `run_seed.scores` | complete |
| gatool/runner.py:78 | `_finite` | complete |
| gatool/runner.py:91 | `_json` | complete |
| gatool/runner.py:108 | `_write_atomic` | complete |
| gatool/runner.py:174 | `_one` | incomplete: says it "Raises nothing but BaseException (a stop)" and does not describe `args`. When writing the error file fails (for example the folder is no longer writable), `_write_atomic` raises OSError out of the `except` block, so `_one` raises OSError, not only a stop |
| gatool/runner.py:187 | `_seed` | complete |
| gatool/runner.py:229 | `_row` | complete |
| gatool/settings.py:378 | `_typed` | complete |
| gatool/settings.py:660 | `_json_state` | complete |
| ssga/reference_ga.py:539 | `Evaluator.__call__` | complete |
| ssga/cpga.py:196 | `_scaled` | complete |
| ssga/cpga.py:549 | `_step` | complete |
| ssga/cpga.py:688 | `Evaluator.__call__` | complete |
| benchmarks/gatool_matrix.py:117 | `_run_group` | complete |

The sample spans 10 of the 14 files and includes the two that REV-M4.1 marked as below standard (`runner._seed` and `runner._json`). Both are now complete at 73bf5bc: each has Args, Returns and Raises. The 17 private items I did not read are small helpers and the nested `update` functions of the four generation loops; the two with no docstring are in F-0257.

## Quality and security
This was a read-only docstring check, not a code review. I ran no product code and judged no behaviour beyond what a docstring claims. Where I checked a claim against the code, the claim held, except for the omissions listed above. I found no secrets in the files I read.

## House standards (docstrings, voice, terms)
- **Docstrings.** 195 of 197 items have one. The longer docstrings follow a Google-style Args, Returns and Raises layout (`fuel.py`, `fom.py`, `compare.py`, `runner.py`, `settings.validate`, `gatool_matrix.py`). The older `ssga` modules and the command-line module use one-paragraph prose docstrings; most of the 28 gaps are there.
- **Comments.** Not in scope for this check. The comments I passed explain *why* (for example the R13 zero-range rule in `CLayout`, and the `shortcut:` marker in `fom.norms`, which names its limit and its upgrade trigger).
- **Voice and terms.** Docstrings use plain, short sentences. The terms of art (selection, pickable, descriptor, old gene, depletion window) are defined in the module docstrings of `fuel.py`, `fom.py` and `genomes.py`.

## Notebook audit (reproduced: not assigned)
No notebook is in scope.

## Test coverage
Tests are out of scope for this check, so I did not read them.

## Load and lean (the load I assumed; lean findings)
The load is one reviewer reading 14 files; nothing runs. Lean does not apply: docstrings are never lean findings. I raise no lean finding.

## Findings raised
- **F-0257** (defect, minor, engineer): two nested functions have no docstring, `validate.chk` at `gatool/settings.py:455` and `blend_open.mix` at `ssga/specpga.py:73`.
- **F-0258** (defect, minor, engineer): 28 docstrings are incomplete against house standard 3 (27 public, 1 private), each listed with file, line, name and what is missing.

## Notes for the Team Lead
- Product code stays at 73bf5bc for this release, so both findings are docstring-only work for a later change. Neither affects behaviour.
- For F-0256 item 2, the manifest can record: docstrings present for 195 of 197 items per QA (REV-M7-docstrings), with F-0257 and F-0258 open.
