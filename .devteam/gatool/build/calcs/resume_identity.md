---
id: CALC-M3.3-resume-identity
type: calc-notebook
author_role: engineer
milestone: M3.3
version: 2
status: draft
owner: team
inputs: [PLAN-MS-001, docs/gatool/spec.md rev 2 Sections 7 and 8, gatool/runner.py, gatool/settings.py, gatool/cli.py, bundle README §3 and §4, bundle src/run_long.sh]
visible_to: [team-lead, architect, engineer, test-engineer, qa-reviewer]
---
# Calculation notebook: resume identity (M3.3)

## 1. Header

| Field | Value |
|---|---|
| id | CALC-M3.3-resume-identity |
| purpose | Show that a gatool run killed mid-way and rerun into the same folder gives the same run files as an unbroken run, and that E9 still refuses another configuration |
| supports | Milestone M3.3 (risk 3 of PLAN-MS-001: long runs under the 2-hour background limit); spec rev 2 §7.2 (E9) and §8.2 (outputs); findings F-0013, F-0014, F-0015 |
| author | Engineer (dispatch D-0001) |
| version | 2 |
| change note | Version 2 (M3.2b, dispatch D-0002, F-0033): Section 7.5 now runs the old code from `git archive d82af71` in `/tmp/m33f13/old` instead of the repository's working tree, so the F-0013 demonstration no longer depends on what that working tree holds. I reran Section 7.5 this way; the output is the same as in version 1 apart from the folder name of the old code (exit 0 then exit 2 with the same hashes for the old code, exit 0 twice for the prototype). Nothing else changed. Version 1: code under test: worktree `/home/user/gatool-proto/m3.3`, branch `proto/m3.3`, commit `99e8e1e` |

Format: Markdown with fenced code blocks (Jupyter is not installed here; PLAN-MS-001, "Notebook format").

## 2. Purpose

Long runs (about 8 to 9 hours for the 560 and 764 cores) must go in chunks of under 2 hours. I answer three questions:

1. If a run is killed after some seeds are finished and while others are in progress, does a rerun of the same command into the same folder skip the finished seeds and redo the rest?
2. Are the resumed folder's files identical to an unbroken run's, file by file, apart from fields that are legitimately run-specific? Which fields are those?
3. Does E9 still refuse the folder when the configuration changes (exit code 2)?

Terms used here:
- **Run files**: `run_seed<k>.json` and `run_seed<k>.txt`, one pair per seed (spec §8.2 item 1).
- **Summary**: `summary.json` and `summary.txt` over every seed in the folder (spec §8.2 item 2).
- **Configuration hash**: the first 16 hex digits of the SHA-256 of the resolved configuration without `run.seeds`, `run.workers` and `run.out` (`gatool.settings.config_hash`).
- **Model identifier**: the toy model's `version` string, for example `bwr-toy-2.0.0+data.4b40e548443b`.
- **Atomic write**: the text goes to a hidden temporary file in the same folder, is flushed to disk, then replaces the target name in one `os.replace` call. A reader sees either the old file, no file, or the whole new file, never part of one.
- **Finished seed**: a seed whose `run_seed<k>.txt` exists and whose `run_seed<k>.json` parses with this configuration hash and model identifier. The `.json` is written last, so it marks the seed finished.

## 3. Inputs and sources

| Name | Value | Units | Source | Why chosen |
|---|---|---|---|---|
| variant | cp+ss+spe | — | assignment D-0001 | Uses every component that keeps state across generations (CP genome, SS, SPE schedule) |
| core | 240 | bundles | assignment | Fastest core |
| seeds | 0 to 5 (6 seeds) | — | assignment | Enough for 3 rounds of 2 parallel seeds |
| ga.pop_size | 10 | — | assignment | Short run |
| ga.n_gen | 5 | generations | assignment | Short run |
| spe.debuts | [3] | generation | my choice | The default debut (25) is past n_gen = 5 and fails E4; 3 keeps the SPE stage change inside the run |
| ga.n_cycles and all others | defaults (spec §5) | — | spec rev 2 | Not part of the question |
| workers | 2 | processes | assignment (other agents share the machine) | Two seeds in progress at a time, so a kill catches one in progress |
| kill signal | SIGKILL to the whole process group | — | my choice | The hardest stop: no Python cleanup, no `finally` blocks; it stands in for the environment ending a background command |
| kill moment | first `run_seed*.json` exists, seed 2 has logged generation 1, `run_seed2.json` absent | — | assignment ("at least one seed done and one in progress") | Seeds 0 and 1 finished, seeds 2 and 3 in progress, 4 and 5 not started |
| changed parameter for E9 | ga.p_mut = 0.3 (default 0.2) | — | my choice | Any parameter in the hash would do |

## 4. Assumptions and limitations

- The gatool code is deterministic per seed for a fixed configuration, whatever the worker count and order (spec §8.3 item 6; tested by `tests/gatool/test_wiring.py::test_workers_same_result`). The identity shown here depends on it.
- U and R are run with the same relative `--out run` from two different parent folders, so `config.run.out` is the same string in both. (With different `--out` strings the files also differ in `config.run.out`; I checked that once, Section 7.4.)
- Both folders are made by the same commit, so `git_commit` matches. A resume across a code change is not detected by E9 (finding F-0014).
- The kill here lands between file writes (mid-generation). A kill during a write is covered by the unit test `tests/gatool/test_resume.py::test_resume_skips_and_redoes`, which plants a leftover temporary file and a lone `.txt` for one seed; I did not try to time a real kill inside the few milliseconds of a write.
- One machine, one file system (local disk). `os.replace` is atomic on POSIX file systems when source and target are in the same folder; I did not test network file systems.

## 5. Method

1. Run the configuration unbroken into folder `U/run`.
2. Start the same command into `R/run` in its own process group (`setsid`). Poll every 0.05 s. At the kill moment (Section 3), send SIGKILL to the whole group. Confirm no process of the group is left alive and list the folder.
3. Rerun the same command into `R/run`. The log's `resume:` line names the skipped seeds; the `seed <k> gen 0` lines name the seeds actually run.
4. Rerun into `R/run` with `--set ga.p_mut=0.3`. Expect exit code 2 and an E9 line.
5. Compare `U/run` and `R/run` file by file with `compare_ur.py`:
   - same file names in both folders;
   - for each `.json`, flatten to key paths and list every path whose value differs (exact equality, floats included);
   - for each `.txt`, list every differing line;
   - then mask only the timing fields (Section 7.2) and require identity of everything else.
6. Negative control: change one value by 1e-12 in a copy of R and confirm the comparison reports it.

### What the code change is (for reference)

In `gatool/runner.py` (commit `99e8e1e`):
- `_write_atomic(path, text)`: temporary file, flush, `fsync`, `os.replace`.
- `_one` writes `run_seed<k>.txt` first and `run_seed<k>.json` last, both atomically. The summary files are written atomically too.
- `finished_seed(od, seed, chash, model_version)`: returns the stored record of a finished seed, else None.
- `run` removes leftover temporary files (`.run_seed*.tmp*`, `.summary.*.tmp*`), skips finished seeds (prints `resume: seeds [...] already finished in <folder>; skipped`), runs the rest, and writes the summary over every seed in the folder.

In `gatool/settings.py`: E9 now runs after the model is built. It refuses a folder whose `run_seed*.json` holds another configuration hash or another model identifier (the old code compared the hash only, and computed it before `spe.frozen_design` took its final value, finding F-0013).

## 6. Code

### 6.1 The experiment driver

It does steps 1 to 4 of the method. `REPO` is the worktree and `W` the scratch folder; both can be overridden.

<!-- file: experiment.sh -->
```bash
#!/usr/bin/env bash
# M3.3 resume experiment: unbroken run into U, killed-and-resumed run into R, then E9 on R.
set -u
REPO=${REPO:-/home/user/gatool-proto/m3.3}     # the proto/m3.3 worktree
W=${W:-/tmp/m33exp/work}                        # scratch folder for U and R
export PYTHONPATH=$REPO PYTHONUNBUFFERED=1
ARGS=(--variant cp+ss+spe --core 240 --seeds 0-5 --workers 2
      --set ga.pop_size=10 --set ga.n_gen=5 --set 'spe.debuts=[3]' --out run --verbose)
rm -rf "$W"; mkdir -p "$W/U" "$W/R"

echo "== 1. unbroken run into U"
(cd "$W/U" && python3 -m gatool run "${ARGS[@]}" > log.txt 2>&1); echo "exit: $?"

echo "== 2. run into R in its own process group, killed with SIGKILL once seeds are finished and seed 2 is under way"
cd "$W/R"
setsid python3 -m gatool run "${ARGS[@]}" > log1.txt 2>&1 &   # setsid execs in place: PID = process group ID
PGID=$!
cd - > /dev/null
for i in $(seq 1 600); do
  if ls "$W"/R/run/run_seed*.json >/dev/null 2>&1 && grep -q "^seed 2 gen   1 " "$W/R/log1.txt" \
     && [ ! -e "$W/R/run/run_seed2.json" ]; then break; fi
  sleep 0.05
done
kill -KILL -- -"$PGID"; wait "$PGID" 2>/dev/null; echo "first run's exit status: $? (137 = SIGKILL)"
sleep 1
echo "processes of the group still alive (state not Z): $(ps -e -o pgid=,stat= | awk -v g="$PGID" '$1==g && $2 !~ /^Z/' | wc -l)"
echo "folder R/run at the kill:"; ls -A "$W/R/run"
echo "last log lines before the kill:"; tail -4 "$W/R/log1.txt"

echo "== 3. rerun into R (same command)"
(cd "$W/R" && python3 -m gatool run "${ARGS[@]}" > log2.txt 2>&1); echo "exit: $?"
grep "^resume:" "$W/R/log2.txt"
echo "seeds run by the rerun: $(grep -o '^seed [0-9]* gen   0 ' "$W/R/log2.txt" | awk '{print $2}' | tr '\n' ' ')"

echo "== 4. E9: rerun into R with a changed parameter (ga.p_mut = 0.3)"
(cd "$W/R" && python3 -m gatool run "${ARGS[@]}" --set ga.p_mut=0.3 > log3.txt 2>&1); echo "exit: $?"
grep "E9" "$W/R/log3.txt"
```

### 6.2 The file-by-file comparison

It does step 5. `TIMING_JSON` and `TIMING_TXT` hold the complete list of fields the comparison is allowed to ignore; anything else that differs makes it print `U and R DIFFER` and exit 1.

<!-- file: compare_ur.py -->
```python
"""Compare run folders U and R file by file (M3.3).

Usage: python3 compare_ur.py U_DIR R_DIR
Prints, per file: byte-identical or not; for JSON files every differing key path; for text files
every differing line.  Then masks the run-specific timing fields named in TIMING_JSON / TIMING_TXT and
reports whether the files are identical after the mask.  Exit code 0 if every file is identical after
the mask and both folders hold the same file names, else 1."""
import json
import os
import re
import sys

# run-specific fields (wall-clock timing only)
TIMING_JSON = re.compile(r"^(time_s|wall_time_s|rows\[\d+\]\.time_s|stats\.time_s\..*)$")
TIMING_TXT = [(re.compile(r"run time [\d.]+ s"), "run time <t> s"),                 # run_seed<k>.txt line 3
              (re.compile(r", wall time [\d.]+ s"), ", wall time <t> s"),            # summary.txt header
              (re.compile(r"^(\s*\d+ .*(True|False))\s+[\d.]+$"), r"\1 <t>")]        # summary.txt time_s column


def leaves(x, p=""):
    """Dict of key path -> leaf value of a JSON object."""
    if isinstance(x, dict):
        out = {}
        for k, v in x.items():
            out.update(leaves(v, f"{p}.{k}" if p else k))
        return out
    if isinstance(x, list):
        out = {}
        for i, v in enumerate(x):
            out.update(leaves(v, f"{p}[{i}]"))
        return out if x else {p: []}
    return {p: x}


def mask_txt(line):
    """A text line with its timing numbers replaced by <t>."""
    for rx, rep in TIMING_TXT:
        line = rx.sub(rep, line)
    return line


def main(u, r):
    """Compare folders u and r; return the exit code."""
    fu, fr = sorted(os.listdir(u)), sorted(os.listdir(r))
    ok = fu == fr
    print(f"files in U: {len(fu)}, in R: {len(fr)}, same names: {fu == fr}")
    print(f"{'file':16s} {'bytes U':>8s} {'bytes R':>8s}  byte-identical  differing fields/lines (all timing?)  identical after mask")
    for fn in sorted(set(fu) | set(fr)):
        a, b = (open(os.path.join(d, fn), "rb").read() for d in (u, r))
        if fn.endswith(".json"):
            la, lb = leaves(json.loads(a)), leaves(json.loads(b))
            diff = sorted(k for k in set(la) | set(lb) if la.get(k, "<missing>") != lb.get(k, "<missing>"))
            other = [k for k in diff if not TIMING_JSON.match(k)]
        else:
            ta, tb = a.decode().splitlines(), b.decode().splitlines()
            diff = [i for i in range(max(len(ta), len(tb))) if (ta + [None] * len(tb))[i] != (tb + [None] * len(ta))[i]]
            other = [i for i in diff if i >= min(len(ta), len(tb)) or mask_txt(ta[i]) != mask_txt(tb[i])]
        same = not other
        ok &= same
        print(f"{fn:16s} {len(a):8d} {len(b):8d}  {str(a == b):14s}  {len(diff):3d} ({'yes' if same else 'NO: ' + str(other[:5])})"
              f"{'':>18s}{same}")
        if diff and fn in ("run_seed0.json", "summary.json", "run_seed2.txt", "summary.txt"):
            print("    differing:", ", ".join(map(str, diff)))
    print("RESULT:", "U and R identical apart from the timing fields" if ok else "U and R DIFFER")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:3]))
```

### 6.3 Negative control

It does step 6: the comparison must catch a change of 1e-12 in one value.

<!-- file: negative_control.sh -->
```bash
#!/usr/bin/env bash
# Copy R, change reported.F_ref of seed 3 by 1e-12, compare with U: must report U and R DIFFER.
W=${W:-/tmp/m33exp/work}
rm -rf "$W/N"; cp -r "$W/R/run" "$W/N"
python3 -c "
import json, sys
p = sys.argv[1]; d = json.load(open(p)); d['reported']['F_ref'] += 1e-12; json.dump(d, open(p, 'w'), indent=1)" "$W/N/run_seed3.json"
python3 "$(dirname "$0")/compare_ur.py" "$W/U/run" "$W/N" | grep -E "^run_seed3.json|^RESULT"
echo "compare exit: ${PIPESTATUS[0]}"
rm -rf "$W/N"
```

## 7. Results

I extracted the three files above from this notebook into an empty folder (`/tmp/m33nb`) and ran them with `W=/tmp/m33nb/work` (Section 9). Whole run: 26 s wall time.

### 7.1 Kill and resume (experiment.sh)

```text
== 1. unbroken run into U
exit: 0
== 2. run into R in its own process group, killed with SIGKILL once seeds are finished and seed 2 is under way
first run's exit status: 137 (137 = SIGKILL)
processes of the group still alive (state not Z): 0
folder R/run at the kill:
run_seed0.json
run_seed0.txt
run_seed1.json
run_seed1.txt
last log lines before the kill:
seed 0 gen   5  best F  797.7573  F_ref of best  797.5768  EFPD  629.5
seed 2 gen   0  best F  793.9580  F_ref of best  793.7684  EFPD  706.0
seed 3 gen   0  best F  797.9911  F_ref of best  797.7925  EFPD  813.4
seed 2 gen   1  best F  793.9580  F_ref of best  793.7684  EFPD  706.0
== 3. rerun into R (same command)
exit: 0
resume: seeds [0, 1] already finished in run; skipped
seeds run by the rerun: 2 3 4 5
== 4. E9: rerun into R with a changed parameter (ga.p_mut = 0.3)
exit: 2
error E9: output folder run holds results of another configuration (hash 4dbd8d9e50099301 vs 3a854dbf076133b8)
```

At the kill, seeds 0 and 1 were finished (both files present), seeds 2 and 3 were in progress (generations 0 and 1 logged, no files), seeds 4 and 5 had not started. The rerun skipped 0 and 1 and ran 2, 3, 4 and 5. E9 refused the changed configuration with exit code 2.

### 7.2 File-by-file comparison (compare_ur.py)

```text
files in U: 14, in R: 14, same names: True
file              bytes U  bytes R  byte-identical  differing fields/lines (all timing?)  identical after mask
run_seed0.json      51498    51497  False             1 (yes)                  True
    differing: time_s
run_seed0.txt        1122     1122  False             1 (yes)                  True
run_seed1.json      51382    51382  False             1 (yes)                  True
run_seed1.txt        1123     1123  False             1 (yes)                  True
run_seed2.json      51741    51741  False             1 (yes)                  True
run_seed2.txt        1123     1123  True              0 (yes)                  True
run_seed3.json      50155    50154  False             1 (yes)                  True
run_seed3.txt        1121     1121  False             1 (yes)                  True
run_seed4.json      52849    52850  False             1 (yes)                  True
run_seed4.txt        1123     1123  False             1 (yes)                  True
run_seed5.json      50836    50835  False             1 (yes)                  True
run_seed5.txt        1123     1123  False             1 (yes)                  True
summary.json         9344     9336  False            11 (yes)                  True
    differing: rows[0].time_s, rows[1].time_s, rows[2].time_s, rows[3].time_s, rows[4].time_s, rows[5].time_s, stats.time_s.max, stats.time_s.mean, stats.time_s.min, stats.time_s.std, wall_time_s
summary.txt          1589     1588  False             6 (yes)                  True
    differing: 0, 2, 3, 5, 6, 7
RESULT: U and R identical apart from the timing fields
compare exit: 0
```

(Line numbers in the `.txt` rows count from 0. `run_seed2.txt` happened to be byte-identical because both runs rounded seed 2's time to the same 0.1 s.)

The **run-specific fields**, the only ones that differ, are all wall-clock timings:

| File | Field | What it is | U, seed 0 | R, seed 0 |
|---|---|---|---|---|
| `run_seed<k>.json` | `time_s` | seconds this seed took | 3.238 | 3.923 |
| `run_seed<k>.txt` | line 3, `run time <t> s` | the same, rounded to 0.1 s | 3.2 | 3.9 |
| `summary.json` | `wall_time_s` | seconds of the invocation that wrote the summary | 11.46 | 7.55 (the rerun only, F-0015) |
| `summary.json` | `rows[k].time_s` | copy of each seed's `time_s` | — | — |
| `summary.json` | `stats.time_s.{mean,std,min,max}` | statistics of the `time_s` over seeds | — | — |
| `summary.txt` | line 1, `wall time <t> s` | `wall_time_s` rounded | 11.5 | 7.6 |
| `summary.txt` | last column (`time_s`) of each seed row | `rows[k].time_s` rounded | — | — |

Every other field is identical, floats compared exactly. Sanity checks on the record:
- `config_hash` 4dbd8d9e50099301 in all 12 run files of both folders; `model_version` bwr-toy-2.0.0+data.4b40e548443b in all; `git_commit` 99e8e1e in all.
- `reported.F_ref` equal bit for bit per seed (seed 0: 732.4947347086021 in both); summary mean F_ref 647.8769981043691 in both; `seeds` [0, 1, 2, 3, 4, 5] in both.
- File names equal; no temporary file is left in either folder.
- The two folders also have the same `config.run.out` ("run"), because I used the same relative `--out`; see 7.4.

### 7.3 Negative control (negative_control.sh)

```text
run_seed3.json      50155    50154  False             2 (NO: ['reported.F_ref'])                  False
RESULT: U and R DIFFER
compare exit: 1
```

A change of 1e-12 in one value is caught, so the comparison is not blind.

### 7.4 Supporting checks

- **Unit tests** (`tests/gatool/test_resume.py`, worktree commit 99e8e1e), 3 passed:
  - `test_resume_skips_and_redoes`: seed 0 finished, seed 1 with only a stray `.txt` and a leftover temporary file `.run_seed1.json.tmp999` (what a kill during a write leaves), seed 2 absent. The rerun runs seeds 1 and 2 only, removes the temporary file, and every `run_seed<k>.json` equals the unbroken run's apart from `time_s` and `config.run.out`.
  - `test_rerun_of_finished_folder_runs_nothing`: a folder with every seed runs no seed and rewrites the summary.
  - `test_e9_refuses_other_config_and_model`: E9 for a changed `ga.p_mut`, and E9 (alone) for a run file carrying another model identifier.
- **Whole suite**: `python3 -m pytest -q -p no:cacheprovider tests/gatool` in the worktree: 74 passed, 3 skipped (71 passed and 3 skipped before the change, plus the 3 new tests).
- **Chunked launch** (the driver script `long_chunk.sh` in build note M3.3, its `LIST` replaced by two short configurations, a (the configuration of Section 3) and b (cp+spe, same settings), `WORKERS=2`, `BUDGET=5` seconds, `MIN_LEFT=0`): seven launches, each but the last ended with "relaunch" (exit 3), until the seventh printed `ALL DONE`; each folder got all 6 seeds and a summary; an eighth launch skipped both configurations. Compared with U, folder `out/a` differs only in `config.run.out` ("out/a" against "run") and the timing fields. `timeout` (SIGTERM to `gatool run`) also stops the pool workers: no worker survived and no run file appeared after the stop.

### 7.5 E9 false refusal before the fix (F-0013)

The old E9 computed the configuration hash before `validate` set `spe.frozen_design` to the library's first fuel type; the run file stores the hash computed after. With a library whose first type is not `A`, adding a seed to the folder of the same configuration was refused. I show it with the 240-core data file with types A and B renamed C and D (all `type` references renamed too), variant `ref`, population 10, 2 generations, 2 cycles: run seed 0 into a folder, then seed 1 into the same folder, once with the old code of commit `d82af71` and once with the worktree (`99e8e1e`). The old code is extracted from the commit with `git archive` into `/tmp/m33f13/old` (its `gatool`, `ssga` and `toybwr`), so the result does not depend on the repository's working tree; the renamed data file is made from that copy's toybwr too.

```bash
rm -rf /tmp/m33f13 && mkdir -p /tmp/m33f13/old && cd /tmp/m33f13 && export PYTHONDONTWRITEBYTECODE=1
git -C /home/user/GeneticAlgorithms archive d82af71 gatool ssga toybwr | tar -x -C /tmp/m33f13/old   # old code, pinned
PYTHONPATH=/tmp/m33f13/old python3 -c "
import json; from toybwr.model import core_data_path
d = json.load(open(core_data_path(240)))
d['fuel_types'] = {'C': d['fuel_types']['A'], 'D': d['fuel_types']['B']}
m = {'A': 'C', 'B': 'D'}
def fix(x):
    if isinstance(x, dict): return {k: (m.get(v, v) if k == 'type' and isinstance(v, str) else fix(v)) for k, v in x.items()}
    if isinstance(x, list): return [fix(i) for i in x]
    return x
json.dump(fix(d), open('cd.json', 'w'))"
for repo in /tmp/m33f13/old /home/user/gatool-proto/m3.3; do rm -rf out; for k in 1 2; do
  PYTHONPATH=$repo python3 -m gatool run --variant ref --data cd.json --seeds $((k-1)) --workers 1 \
    --set ga.pop_size=10 --set ga.n_gen=2 --set ga.n_cycles=2 --out out > log$k 2>&1
  echo "$repo run $k exit $?"; grep -E "^error" log$k; done; done
```
```text
/tmp/m33f13/old run 1 exit 0
/tmp/m33f13/old run 2 exit 2
error E9: output folder out holds results of another configuration (hash e40805b385235bef vs 4828b592e2782d1a)
/home/user/gatool-proto/m3.3 run 1 exit 0
/home/user/gatool-proto/m3.3 run 2 exit 0
```
The old code refuses its own configuration; the prototype accepts it. This matters for resume and for fuel selections (M4.2) whose first type is not `A`.

## 8. Conclusions

- The assumption holds. A run killed with SIGKILL mid-way and rerun with the same command into the same folder skips the finished seeds, redoes the interrupted and unstarted ones, and gives run files and a summary identical to an unbroken run, except for the wall-clock timing fields listed in 7.2.
- E9 still refuses another configuration (exit code 2) and now also refuses another model identifier.
- At most the seeds in progress at the stop are lost: with 4 workers on the 560 and 764 cores (5 to 13 min a seed), about 13 minutes of wall time per interruption. Long runs can go in chunks under 2 hours by relaunching the same command (build note M3.3).
- Proceed: M3.3 gives a **proceed** decision for the resumable runs. Three points need a decision before M4 ports the code: F-0013 (fixed here, needs the port), F-0014 (a resume across a code change is not refused) and F-0015 (meaning of the summary wall time after a resume).

## 9. How to reproduce

Environment: Linux, Python 3.13.18, numpy 2.5.3, pytest 9.1.1, 4 cores (2 used). `setsid`, `timeout`, `ps` and `pgrep` from util-linux / coreutils / procps.

1. Check out the code: `git -C /home/user/GeneticAlgorithms worktree add /home/user/gatool-proto/m3.3 proto/m3.3` (already present here), commit `99e8e1e`.
2. Copy the three fenced files of Section 6 (each follows a `<!-- file: NAME -->` line) into an empty folder, or extract them:
```bash
mkdir -p /tmp/m33nb && cd /tmp/m33nb && python3 - <<'PY'
import re
s = open("/home/user/GeneticAlgorithms/.devteam/gatool/build/calcs/resume_identity.md").read()
for name, body in re.findall(r"<!-- file: (\S+) -->\n```\w+\n(.*?)```\n", s, re.S):
    open(name, "w").write(body)
PY
```
3. Run (about 30 s):
```bash
cd /tmp/m33nb && export W=/tmp/m33nb/work REPO=/home/user/gatool-proto/m3.3
bash experiment.sh 2>&1 | grep -v "^experiment.sh: line"     # drops bash's "Killed" job notice
python3 compare_ur.py $W/U/run $W/R/run; echo "compare exit: $?"
bash negative_control.sh
```
4. Expected: Sections 7.1 to 7.3. The timing values and the exact log lines at the kill moment change from run to run; the seeds finished at the kill may differ if the machine is loaded, but the `RESULT` line, the exit codes (0, 137, 0, 2, 0, 1) and the E9 line must match.
5. Unit tests: `cd /home/user/gatool-proto/m3.3 && python3 -m pytest -q -p no:cacheprovider tests/gatool` (about 1 minute; one existing test uses 4 workers).
