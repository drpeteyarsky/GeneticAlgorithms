---
id: QUEUE
type: queue
author_role: liaison
version: 1
status: active
visible_to: [team-lead, liaison]
---
# Maintenance queue (bwr-toy-model)

| Item | Source | Size | Status | Note |
|---|---|---|---|---|
| F-0636 GA-side test of T-26 (`python -m ssga.bwr_toy --fresh-types ALL` gives the hint and exits 2) | MC-01, D-0047 triage | S | queued | Checked by hand at 2.1.0 (MC-7i). Adding it changes the published `tests/` count, so it waits for the next cycle. |
