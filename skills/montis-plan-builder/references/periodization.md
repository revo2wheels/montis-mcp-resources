# Periodization targets

This is the deterministic layer of the Montis plan builder. It fixes the **weekly load ramp** and the **block/recovery structure** so the plan's periodization is mathematically correct and not left to the model's judgement.

Prefer running `scripts/periodization.js` (a verbatim, dependency-free port of the Montis engine functions) to compute the numbers. Only follow the rules below by hand when you cannot run the script. **Do not free-hand the TSS ramp** — small drift compounds across a block and breaks the periodization.

The best fidelity is to call a Montis MCP tool for these targets if one is exposed (`tools/list`). Absent that, use the script, then the rules.

## Inputs (load constraints)

- `duration_weeks` — clamped to 1..48 (default 8).
- `block_cycle` — `"L:R"`, loading:recovery weeks, e.g. `"3:1"`, `"2:1"`, `"4:1"` (default `3:1`).
- `starting_tss` — week-1 weekly TSS, min 50 (default 350).
- `weekly_target_hours` — min 1 (default 8).
- `training_frequency` — endurance sessions per week, clamped 2..7 (default 4); strength is extra.
- `load_progression_limits.week_2_growth_pct` / `week_3_growth_pct` — default 6 each.
- `recovery_week_reduction` — percent, clamped 15..60 (default 40).
- `theme` — `MAINTAIN` (or STABILIZE/CONSISTENCY), `BUILD` (or PROGRESS), else treated as general/base.

## Week classification

For week index `i` (0-based): `cycleLen = L + R`; `cyclePos = i mod cycleLen`; `cycleNum = floor(i / cycleLen)`. A week is a **recovery** week when `cyclePos >= L`, otherwise a **loading** week.

## Loading-week TSS ramp

Let `g2 = week_2_growth_pct`, `g3 = week_3_growth_pct` (percent).

- **MAINTAIN** (hours stay tight to target):
  - pos 0: `tss = startTss`, `hours = targetHours`
  - pos 1: `tss = round(startTss × (1 + g2/100))`, `hours = targetHours`
  - pos 2: `tss = round( round(startTss×(1+g2/100)) × (1 + g3/100) )`, `hours = round(targetHours×1.03, .1)`
  - pos ≥3 (e.g. 4:1): `tss = round(prevWeekTss × (1 + g3/100))`, `hours = round(targetHours×1.04, .1)`
- **BUILD** (expands across cycles): let `blockBaseTss = cycleNum==0 ? startTss : round(startTss × 1.04^cycleNum)` and `blockBaseHours = cycleNum==0 ? targetHours : round(targetHours × 1.03^cycleNum, .1)`. Then within the block use the same pos-0/1/2 pattern as MAINTAIN but anchored to `blockBaseTss`/`blockBaseHours`, with hours growing modestly (`blockBaseHours × (1 + (g2/100)×0.4)` at pos 1, etc.).
- **General/base**: pos 0 = start; pos 1 = `round(startTss×(1+g2/100))`, `hours = targetHours×(1+(g2/100)×0.3)`; pos ≥2 = `round(prevWeekTss×(1+g3/100))`, `hours = targetHours×1.04`.

## Recovery-week ramp

`tss = round(prevWeekTss × (1 − recovery_week_reduction/100))`; `hours = round(targetHours × (1 − (recovery_week_reduction/100)×0.75), .1)`.

## Per-week output

`{ index, phase: "load"|"recovery", target_tss, target_hours, target_duration_minutes: round(hours×60), training_frequency }`.

### Worked example — MAINTAIN, 3:1, startTss 350, growth 6/6, targetHours 8

| Week | Phase | target_tss | target_hours |
|---|---|---|---|
| 1 | load | 350 | 8.0 |
| 2 | load | 371 | 8.0 |
| 3 | load | 393 | 8.2 |
| 4 | recovery | 236 | 5.6 |
| 5 | load | 350 | 8.0 |
| … | … | … | … |

## Minutes and load from the steps

The model writes each week to its targets (`SKILL.md` step 4), and a general plan then stands as written: no session is lengthened afterwards to make up a week's total. Do not run the script's `harmonize` command. A race plan has its own reconcile commands (`references/race_plans.md`).

Take each session's figures from its own steps:

- `duration_minutes` = the sum of the step lengths, repeats counted.
- `tss` = the sum over the steps of hours × (intensity ÷ 100)² × 100, with intensity as a percent of threshold. A range counts at its middle, and so does a zone: Z1 49.5, Z2 65, Z3 82.5, Z4 97.5, Z5 112.5, Z6 135, Z7 157.5.
- A strength session, a note and a session with a step in distance keep the figures they were given.

## Session text cleanup (`sanitize`)

Before writing to the calendar, clean each `description` with the Intervals.icu rules in `references/workoutsv2.md` (also implemented in `scripts/periodization.js → sanitizeWorkoutDescription`):

- every step line starts with `"- "`;
- in a text whose steps carry `"-"`, a line without one (a heading or a note) is text, never a step, and stays as written; only a text with no `"-"` line at all gets `"- "` put in front of its lengths;
- no absolute values in parentheses (`(159w)`, `(160bpm)`, `(Zone 2)`);
- for cycling, `"100% FTP"` → `"100%"`; strip trailing duplicate watts (`"- 20m 100% 250w"` → `"- 20m 100%"`);
- repeat headers (`Main Set 3x`) on their own line, no leading hyphen, one blank line before and after;
- strength/yoga/core sessions keep their markdown (sets × reps @ RPE), never endurance/percent syntax.
