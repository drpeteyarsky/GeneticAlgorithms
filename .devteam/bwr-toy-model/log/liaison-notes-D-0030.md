# Liaison notes D-0029
- ~08:50Z TL D-0029 (cycle 3, ~45 min): F-0342 Architect closes, F-0347 QA closes; F-0343 limits from B-8.2 (keff 1e-5, maps 1e-4, two flags equal) -> SPEC-TECH v7.14 + lock_limits.py; F-0344 all into F-0335 commit; F-0345 pointer stays (bundle shipped in 9b1f42d), add pre-2.0.0 note; glossary 'reproducibility limit' = Writer's reading. PR ~4 h after Pete answers (tell him in 10:00Z nudge).
- Resumed Architect, Engineer, Writer, QA with D-0029 prompts; TE after Engineer.
- QA D-0029: F-0347 closed.
- Architect D-0029: SPEC-TECH v7.14 7.4 reproducibility limits (F-0343 waits Engineer confirm); F-0342 closed.
- Writer D-0029: F-0345 closed (pre-2.0.0 note); glossary v4 'Reproducibility limit' (B-8.2 id omitted per F-0339); guide v5 section 9 table (solve_core k 1e-5, maps 1e-4; flags identical). Writer saw v7.13 (staged before v7.14) - values follow ruling which v7.14 encodes. docs/fragments/M4.1-health-check.md old wording (not shipped).
- Engineer D-0029: F-0335 v2 (F-0343 limits in lock_limits.py match v7.14; F-0344 fixes; model-only now 397p/8s; forced-difference 5 fail both locks). F-0343 fixed-pending-confirmation (TL/Liaison close), F-0344 for TE. Resumed TE (review) and Writer (v2 texts, skip counts).
- Writer D-0029 part 2: guide v6 follows F-0335 v2 (405 = 397+8 with/without GA code; stop messages; '0 in messages' - inferred for cost/n_fresh/n_lim, TE to check after commit). Remaining internal id: guarded-copy '(SPEC-TECH-001 5.5)' (outside F-0335). Waiting: TE review.
- TE D-0029: F-0335 v2 review passes; F-0344 closed. New F-0351 (polish, TL): test_cli.py:113 'B0', test_physics.py:901/1125 SPEC ids (only show if broken). Cite 7.2 should be 7.6 (no finding). Cycle 3 done; returns to TL.
- ~09:00Z TL D-0030: F-0343 closed; F-0351 -> patch v3 (user terms, _2.0.0 for B0; 7.2->7.6 comments); SPEC-TECH 5.5 guarded-copy stays. Engineer (F-0354) patch v3, TE (F-0355) review. Then team idle until Pete.
