---
name: montis-plan-builder
description: Build a multi-week, block-periodised Montis training plan from authorized Intervals.icu data — governed weekly TSS/hours targets, event-aware structure, race plans for an A race in Run (marathon, half, 10K, 5K, 50 km, 100 km), Ride (crit, road race, time trial, cyclocross, XC MTB, gran fondo, gravel), Nordic ski, triathlon, duathlon and rowing, race seasons, training models, valid Intervals.icu workouts — and write it to the athlete's calendar on confirmation.
metadata:
  version: "2.0.15"
  updated: "2026-12-22"
---

# Montis Plan Builder

> Version 2.0.15, updated 2026-12-22. If you installed this skill from a zip file, there is no automatic update: delete it in Claude or ChatGPT and upload the latest zip from montis.icu.

Generate a full, multi-week periodised training plan (the app's "Plan Builder" workflow) for the connected athlete or an authorized coached athlete, then write it to their Intervals.icu calendar. This is the structured, whole-block planner: it sets a deterministic weekly load ramp, and every week is written to its targets. For a single workout or a conversational "what should I do next", use the `montis-coaching` skill instead.

Use only with authorized Montis.icu / Intervals.icu data via the hosted MCP at `https://montis.icu/mcp`. Never invent athlete numbers; read them.

## Workflow

Follow these steps in order. Do not skip the deterministic target step — the plan's periodization depends on it.

### 1. Gather plan parameters (ask the athlete; offer sensible defaults)

- **Duration** in weeks (1–48) and the **start** (default: next Monday).
- **Periodisation theme**: `MAINTAIN` (hold fitness / consistency), `BUILD` (progressive expansion), `IMPROVE_FTP` or `BASE`. If a target event is set, align the theme to it; only an A race gets a taper.
- **Training model** (Ride, Nordic ski, triathlon, duathlon, rowing; Run without a race): **Theme decides** (default), Polarised, Pyramidal / sub-threshold, Rønnestad pre-fatigued + strength (with compressed peaking on a race plan of 8 weeks or more), or Norwegian singles for Run. `scripts/race_plan.js models Run` (a Run plan) or `models Ride` (every other sport) prints their rules; on a race plan the event rules set the sessions and the model sets the split of the week around them.
- **Block cycle** loading:recovery, e.g. `3:1`, `2:1`, `4:1` (default `3:1`).
- **Starting weekly TSS**, **weekly target hours**, **training days per week** (2–7; these are endurance sessions, strength is extra).
- **Growth limits** (default +6% week-2 and week-3) and **recovery-week reduction** (default 40%).
- **Primary sport** and whether to include **auxiliary disciplines**: strength, activation, recovery — and whether auxiliaries may share a day with the primary sport (`allow_multi_day_aux`). With strength and no race in the plan, ask **Build** (2 strength sessions a week, the default) or **Keep** (1 a week); step 4 has the counts.
- **Target event(s)**, priority, date, terrain.
- Any **custom instructions**.

**Race plan:** a plan up to a race in Run (marathon, half marathon, 10K, 5K, 50 km, 100 km, backyard), Ride (crit, road race, time trial, cyclocross, XC MTB, gran fondo, gravel), Nordic ski (10 km to 90 km), triathlon or duathlon (sprint to Ironman) or rowing (2 km, head race, half and full marathon) is a race plan. Its weeks come from the athlete's own last 4 weeks of that sport and the race, not from the start TSS, block cycle and growth limits above: see `references/race_plans.md`. Only an A race gets a taper. A plan up to a B or C race takes its race plan with no taper (`"no_taper": true`): the build runs on to the race, the week before the race at 90%, race week at 75% with no long session.

**Race season:** three or more races on the calendar inside a plan up to a date (Ride, Run, Nordic ski, rowing) make a race season: each race is its week's hard session, one quality session midweek, openers the day before, the long session the day after a short race, the load held at the start. Ask whether the athlete wants the races treated so; see `references/race_plans.md` step 6.

**Race load:** a race inside the plan with no planned load counts an estimate from the race studies through the athlete's LTHR and max HR (runs by pace; a time trial, and a gravel or ultra race of 8 hours and longer, at an intensity from published race power, with no heart rate in it): `scripts/race_plan.js race-load`. Show it as an estimate (≈) and count it in the week.

### 2. Read the athlete context — the weekly report is the primary source

**Lead with one call: `run_weekly`** (use `overview=true`, or `workflow=true` for the coaching/execution view). The weekly report already carries almost all the context the plan needs — current phase, ADE directive, load (CTL/ATL/TSB, ACWR), physiology/readiness, event targets, planned-vs-completed, and the prescription anchors. Read it before generating; do not answer from memory. See `references/tools_mcp.md`.

Only add a call when the weekly report does **not** supply what you need:

- `get_calendar` over the plan's date range, before step 3 — to read days off, place workouts and preserve/avoid existing events and races. Leave out `lite`: the lite reply has no days-off marks.
- `get_profile` / `get_sport_settings` — only if the weekly report lacks FTP/CP, threshold pace, LTHR or zones.

**Days off and limited days** come from the `get_calendar` reply. Any entry (holiday, note, sick, injured) can carry `training_availability`:

- `UNAVAILABLE`: no training on those days.
- `LIMITED`: at most `max_training_time` (in seconds) a day and only the sports in `can_train_sports`, where the entry gives them; with neither, an easy session or rest only.
- An entry of more than one day runs from `start_date_local` to the day before `end_date_local`. A day that is both is `UNAVAILABLE`.
- An entry that began before the `start` you ask for is not in the reply: ask the athlete about a break already under way.

Tell the athlete which days you found.

Do not fan out across `run_season`, `coach_cockpit`, `get_wellness` etc. as well — that is slow and unnecessary; the weekly report is the context. Include any **curated progression pathways** the athlete supplies (with a `suggested_target` per pathway). Assemble what you read into a compact context object organised by the priority hierarchy below.

### 3. Compute the deterministic weekly targets — do not free-hand this

Compute per-week `target_tss`, `target_hours`, `target_duration_minutes`, `phase` (load/recovery) and `training_frequency` from the load constraints and theme, using, in order of preference:

1. a Montis MCP tool for plan targets if `tools/list` exposes one;
2. otherwise run `scripts/periodization.js targets '<loadConstraintsJSON>' '<theme>'`;
3. otherwise follow `references/periodization.md` by hand.

These numbers are governance. An LLM will not reliably reproduce the compounding ramp and block/recovery math.

**In a race plan, use `scripts/race_plan.js` instead** (`references/race_plans.md`, steps 1 to 6):
- `detect` names the event, for every sport.
- `get_activities` over the last 28 days with `run-baseline`, `ride-baseline`, `ski-baseline`, `row-baseline` or `tri-baseline` gives the start.
- `run-weeks`, `ride-weeks`, `ski-weeks`, `row-weeks` or `tri-weeks` sets each week: its kind (build, lighter, peak, taper, race week, season), load and hours, the long session, race-pace or race-effort minutes, the hard sessions with their minutes, strength sessions, and for a triathlon the hours and sessions per sport.
- In a race season, `race-load` gives what each race counts, and a season week's targets are the training alone.
- Without the script, follow the rules in that reference by hand.

**Then fit the weeks to the calendar**, in this order:
1. **Days off, in every plan:** free days = 7 − the week's days off. Multiply `target_tss`, `target_hours` and `target_duration_minutes` by free days ÷ 7, and hold `training_frequency` to the free days at most. Limited days change no target.
2. **Strength alone on its day, in a general plan** (`allow_multi_day_aux` off): `training_frequency` is at most the free days minus the week's strength sessions (step 4), and at least 1. This does not apply to Nordic ski, rowing, triathlon or duathlon.
3. **A race inside a general plan:** the week's targets are the training alone. Take the race's load and minutes off `target_tss` and `target_duration_minutes`, never going below 40% of either, and take one session off `training_frequency` for each race (at least 1 stays). A race with no planned load counts its estimate (`race-load`).

### 4. Generate the plan (LLM)

Draft the sessions for every week. The model chooses session selection, titles, descriptions, intra-week distribution and the rationale — **within** the fixed targets and the rules below.

**Strict priority hierarchy — lower layers must never contradict higher layers:**

1. **Hard overrides** — athlete directives, injuries, explicit custom instructions.
2. **Plan governance** — microcycle phase, event taper, the weekly TSS/hours targets from step 3, sport constraints.
3. **Prescription anchors** — FTP, CP, personalised Z2 / LT1, threshold pace, LTHR. `threshold_pace` is in metres per second for every sport, whatever `pace_units` says (3.92 is 4:15/km).
4. **Progression evidence** — ESPE / performance-intelligence matching the theme, and curated progression pathways. If a curated pathway is provided, incorporate its next progressive step; a pathway's `suggested_target` is authoritative for that quality session.

**Load & progression governance (mandatory):**

1. **Weekly load adherence** — write each week so that its sessions' `tss` sum to `target_tss` within ±3%, and `duration_minutes` to `target_duration_minutes` within ±5%. Put the flex into the steps of the aerobic Z2 endurance sessions. A session's `duration_minutes` is the sum of its step lines, never more; a rest note has 0 minutes and 0 TSS. Each week has exactly `training_frequency` endurance sessions, and the strength sessions are written in addition: 4 training days and 2 strength sessions make 6 sessions. Strength counts in the week's minutes and TSS. In a general plan, date every entry inside its own week, and never write two sessions of the plan's sport on one day (a triathlon or duathlon plan may). Week 1 must not fall below its starting TSS, unless days off or a race lower its target.
2. **Volume envelope** — for `MAINTAIN`, keep weekly hours within +5% of target; do not create 14-hour weeks when target is 11.6h.
3. **Key-session progression** — across loading weeks in a block, recurring quality sessions progress **monotonically** (never regress interval duration, work-in-zone or intensity); if a pathway says `REPEAT_FOR_CONFIRMATION`, hold the exact prescription until confirmed. Reduce only in designated recovery weeks.
4. **Rationale numeric integrity** — every number in the rationale must match the actual sessions generated.

**Days off:** write nothing on an `UNAVAILABLE` day, no workout and no rest note, and do not raise the other days to make up for it. Put the week's long session on the last free day before the days off, and the hard session on a free day that is not the day before the long session. A week with no free day stays empty. A session on a `LIMITED` day fits that day's limit; the rest of the week's work goes on the other days.

**A week with a race, in a general plan:**
- The race is on the calendar and is one of the week's hard sessions. Write nothing on race day.
- Write one interval session, 4 or more days before the race. Every other session is easy (Z1 to Z2), apart from the openers.
- Openers the day before the race: about 45 minutes, never longer.
- The long session goes on the day after the race (an easy session in a recovery week), only when that day is in the same week. When the race is on the week's last day, that week has no long session.
- No long session in the 3 days before the race. A long ride is at most the race type's longest ride (`references/race_plans.md`, Ride rules).
- `target_duration_minutes` is a ceiling here: the week may add up to less, never more.

**In a race plan**, add the session rules that `run-prompt`, `ride-prompt`, `ski-prompt`, `row-prompt` or `tri-prompt` prints. They outrank the load rules above where the two differ:
- `training_frequency` is the number of sessions to write, already one fewer in a week with a race; every other day is a rest note, unless it holds a strength session; the race is on top of the week's target.
- The long session is exactly its set length, with no spare minutes moved into it; race-pace, tempo and hard minutes are written as given.
- Every session is the race's sport, and a rest day is a note. Race day holds no workout: the race is already on the calendar.
- Openers the day before a race and the race-week sharpener are the library's own sessions (Race Openers, Race Week Sharpener, Ski Openers, Row Openers).

**Strength, how many a week:**
- **Run, Ride and every plan not named below:** 2 in base and build weeks (a general plan's loading weeks). 1 in peak, taper and easy weeks (lighter or recovery), and in the week of a B or C race. None in the week of an A race or in the 7 days before it. None in the last week of a plan that runs up to a test. With no race in the plan, Build is these counts and Keep is 1 a week.
  - In a race plan, read the count from `week_kind`. `run-weeks` gives no strength figure, and the `strength_sessions` from `ride-weeks` is XC strength only (0 for every other event). Give the reconcile step the targets as the script returned them.
- **Rønnestad model (Ride):** exactly 2 a week, but none in the week of an A race or in the 7 days before it.
- **XC strength, and Nordic ski, rowing, triathlon and duathlon race plans:** `strength_sessions` as the script gives it, race week included.
- **Nordic ski, rowing, triathlon and duathlon without a race:** 2 in a loading week, 1 in a recovery week.

**Strength, which day:**
- A **hard session** is any VO2 max, anaerobic, threshold, sweet spot, race-effort, sprint or test session, and a race. A long ride is hard from 180 minutes or 150 TSS; a shorter, lighter one is easy. In any other sport the week's long session is always hard.
- Never the day before a hard session. Place it on the day after a hard session, or on an easy or rest day followed by an easy or rest day.
- Two strength sessions in a week are at least two days apart.
- It is the only session on its day. With `allow_multi_day_aux` on, it may share a day with an easy session, or go on the day of a hard session: after it, several hours apart. The next day still holds no hard session.
- **XC strength** keeps its own rule: the second session of an easy-ride day, never alone, never the day before a hard session or the long ride, and at least three days before a race.
- **Nordic ski, rowing, triathlon and duathlon** keep theirs: on a day with an easy session or a rest day, never the day before a hard session; in a triathlon or duathlon also never the day before the long ride; without a race, never the day before the long session.

For **strength** and other auxiliaries, also follow `references/strength_skill.md` (event type `WeightTraining`, sets×reps @ RPE, no endurance/percent syntax, endurance-first interference rules, phase-dependent and single-variable progression).

**Workout step formatting — strict, at generation time** (the full rules are in `references/workoutsv2.md`; read it before writing any workout — these are the non-negotiable ones):

- **Every step line starts with `"- "`** (hyphen + space). Give every step a duration or distance, and exactly **one** intensity anchor.
- **No absolute values in parentheses** — never `(159w)`, `(160bpm)`, `(Zone 2)` — and no trailing duplicate watts (`"- 20m 100% 250w"` → `"- 20m 100%"`).
- **Repeat blocks**: put the repeat header (`Main Set 3x`, or `3x`) on **its own line with no leading hyphen**, and leave **one blank line before and after** the block; steps inside start with `"- "`.
- **Per-sport intensity anchor:**
  - **Ride/bike** with FTP → bare `%` of FTP (`"- 10m 85%"`, `"- 8m 105%"`); no FTP → heart rate (`"- 15m 75% HR"`, `"- 5m 80% LTHR"`, `"- 20m 145bpm"`). Never write `"% FTP"` — bare `%` only.
  - **Run** → the first metric in the run's `load_order` (Intervals.icu Training Load Priority, `meta.athlete.profiles.run.load_order`) that has a threshold set: `POWER` → bare `%` of FTP (`"- 10m 75%"`), `PACE` → pace (`"- 10m 5:00/km Pace"`, `"- 4m 105% Pace"`), `HR` → `% LTHR` or HR zones (`"- 10m 95% LTHR"`, `"- 40m Z2 HR"`). An explicit athlete request wins. If `load_order` is unknown: pace, never bare `%`.
  - **Swim** → pace per 100 (`"- 100mtr 1:45/100m Pace"`) or distance pace; never bare `%`. Metres are written `mtr`: Intervals.icu reads `100m` as 100 minutes.
  - **Strength (`WeightTraining`)** → `movement sets×reps @ RPE/RIR` (`"- Goblet Squat 3x8 @ RPE 7"`); never endurance/percent/pace syntax. Don't invent kg/lb loads unless the athlete gave them.
  - **Yoga/mobility/recovery** → simple steady instruction, no complex intensity.
- **Output raw JSON only** — no markdown fences, no prose around it.

Example (cycling):

```text
- Warmup 20m 50%

Main Set 3x
- 8m 95%
- 4m 50%

- Cooldown 15m 50%
```

Produce this JSON shape:

```json
{
  "rationale": {
    "target_theme": "...", "training_load": "...", "recovery": "...",
    "completed_vs_prescribed": "...", "upcoming_events": "...",
    "overall_coaching_verdict": "..."
  },
  "weeks": {
    "1": [ { "title": "...", "type": "...", "description": "...", "duration_minutes": 60, "tss": 50, "date": "YYYY-MM-DD" } ]
  }
}
```

### 5. Check and clean (deterministic)

- **A general plan stands as written.** Do not run `harmonize`, and never lengthen a session afterwards to make up a week's total. Read each session's minutes and load from its own steps (`references/periodization.md`); a strength session keeps its own figures.
- In a general plan with a race: remove anything dated on race day, and cut a ride that is over the race type's longest ride to that length, from its easy steps.
- Clean every `description` with `sanitizeWorkoutDescription` (`scripts/periodization.js sanitize`) so each step is valid Intervals.icu DSL.
- **In a race plan**, reconcile with `scripts/race_plan.js run-reconcile`, `ride-reconcile`, `ski-reconcile`, `row-reconcile` or `tri-reconcile`. It does the following:
  - Minutes and load come from each session's own steps, the long session keeps its set length, every empty day gets a rest note, race day holds nothing.
  - Ride only: a lighter, taper or race week keeps the Race Week Sharpener, and an XC strength session on the wrong day moves to an easy-ride day at least three days before the race. Give `ride-reconcile` the days off, so they get no rest note.
  - Then check: if more than a quarter of the sessions have no step lines, or (Ride) most build and peak weeks have no work above 105%, write those weeks again.

### 6. Always show the plan first (never write on this step)

Present the finished plan to the athlete before touching the calendar:

- the weekly targets (phase, TSS, hours) and the per-week sessions, plus the rationale;
- the total number of weeks and the exact date range;
- a note of any existing planned workouts your plan would overlap or replace.

**Present it visually, matched to the client:**

- **Always** render a per-week table — day, sport, title, duration, TSS — with a simple bar for each week's total TSS against `target_tss` (e.g. unicode block bars), so the ramp is readable in plain text. Give the % change on the week before, so rises, lighter weeks and the taper show. A race plan's table also gives each week's kind and the sport's own columns: the long session, race-pace or race-effort minutes, the hard sessions, strength, and for a triathlon the hours per sport; a race's estimated load shows with ≈.
- **On clients that render rich content** (claude.ai and Claude Code artifacts): also produce an HTML/SVG view that draws each workout as zone-coloured step segments (parse the `- <dur> <intensity>` steps and the `Main Set Nx` repeats) and a weekly TSS-vs-target chart — a lightweight echo of the app's visualiser. Keep it read-only. On ChatGPT or other text-only surfaces, skip the artifact and rely on the table.
- Never block the plan summary or the commit step on the visual — the table is the source of truth; the artifact is a convenience.

Then ask what to commit — all of it, or a specific week range. This step writes nothing.

**Changes before commit:** the athlete can ask to move, swap, lengthen, add or remove sessions in any weeks. Show each change first, and ask which weeks when they haven't said. Make it only once they agree. Their changes stand even past the plan's own rules, such as a longer long run, as it's their plan. Don't regenerate a plan they have changed without saying their changes will be lost.

### 7. Commit only after explicit confirmation

- Write only what the athlete confirmed. Follow `references/workoutsv2.md` and the Calendar Safety rules below.
- Write with a single bulk `calendar_write` call carrying `planned_workouts[]`: each `{ date, title, name, type, category: "WORKOUT", description, duration_minutes, tss }`.
- Preserve races and existing events the athlete did not ask to change; skip past dates. Remove overlapping existing WORKOUT events with `calendar_delete` only after the athlete has confirmed the replacement.
- Report back what was written (weeks and dates), and any errors plainly.

## Calendar safety and authorization

- Confirm explicitly before any `calendar_write` that may replace events, and before any `calendar_delete`. Identify the exact events and dates. Do not delete-and-recreate when an update is possible.
- Act only on the connected athlete, or an authorized coached athlete (pass `athleteID`). Respect the hosted service's entitlement and authorization; report a returned error and any `reconnect_url` plainly.

## What this skill does not do (vs the app's Plan Builder)

The interactive app extras are not part of this skill: the drag-drop step editor, the live in-app TSS/hours chart and per-step visualiser, saved-plan history/templates, and click-to-select week/day commit. The plan is still shown visually (a table everywhere, and a read-only zone-block / TSS-chart artifact on Claude — see step 6), but that is a static echo, not the app's editable visualiser. Selective commit is handled conversationally ("commit weeks 1–4?"). Everything that determines plan quality — the governed targets, the generation rules, the race plans' reconcile step and DSL validity — is preserved.

## References

- `references/periodization.md` — the deterministic ramp, block/recovery math, minutes and load from a session's steps, and DSL cleanup (with a worked example). Read before step 3/5.
- `references/race_plans.md` — race plans for an A race in Run, Ride, Nordic ski, triathlon, duathlon and rowing: when they apply, the steps, race seasons, the race-load estimate, the training models, and the rules for each distance and event. Read before step 3 of a race plan.
- `scripts/race_plan.js` — the Montis app's own race plan code for all five sports, bundled and dependency-free: event detection, the athlete's start, the weeks, the session rules, the race-load estimate, the training models and reconciliation. Run it with no arguments for its commands.
- `references/workoutsv2.md` — Intervals.icu workout and interval construction rules. Read before writing any workout or calendar event.
- `references/strength_skill.md` — strength methodology, progression and endurance-strength integration.
- `references/tools_mcp.md` — exact MCP tool selection, parameters, sequencing and error handling.
- `scripts/periodization.js` — runnable, dependency-free port of the Montis target and sanitise functions (its `harmonize` command is no longer part of the flow).
