# Question map: Training load (coaching)

What to read before answering each question of this topic. A report counts whether it is the cached copy or a new run.

## Group 1
- Questions: Is my current training load sustainable? | Am I accumulating productive stress or excessive load?
- Reports: Weekly report (last 7 days)

## Group 2
- Questions: Is load progression aligned with recent adaptation? | Is training demand increasing faster than adaptation? | Is the load pattern reinforcing progression? | Is accumulated stress producing meaningful adaptation?
- Reports: Weekly report, Season report (last 84 days vs the 84 days before (power curves in the report); load for the same two windows)
- Tools: get_activities
- How: get_activities with each ESPE window's dates (icu_training_load, moving_time, icu_zone_times) for the load of both windows; the season weekly rows cover the light window (105 days) only, not the earlier ESPE window; ESPE covers Ride and Run only; other sports: get_power_curves or get_pace_curves without a Montis rating

## Group 3
- Questions: Is the training load progressing smoothly? | Is the workload building consistently across weeks? | Is load progression stable or fluctuating excessively? | Is my weekly stress aligned with recent training history? | Is the load trajectory stable or volatile? | Is workload stability improving across the block? | Is my training demand evolving steadily? | Is weekly load increasing within a manageable range? | Is workload building progressively rather than abruptly? | Is weekly load stabilizing at a higher level?
- Reports: Weekly report, Season report (weekly rows of the last 105 days (season))
- Tools: get_activities
- How: icu_training_load, icu_ctl, icu_atl per session for any range

## Group 4
- Questions: Am I accumulating stress faster than recovery capacity? | Is the load pattern supporting resilience? | Is training demand exceeding recovery capacity?
- Reports: Weekly report, Wellness report (last 7 days, wellness over the last 42 days)
- Tools: get_wellness
- How: date = today for today's row

## Group 5
- Questions: Is the current load supporting adaptation?
- Reports: Weekly report, Season report (last 84 days vs the 84 days before (power curves in the report))

## Group 6
- Questions: Am I sustaining higher loads comfortably? | Is load progression becoming easier to sustain?
- Reports: Weekly report, Season report, Wellness report (weekly rows of the last 105 days (season); wellness over the last 42 days)
- Tools: get_activities, get_wellness
- How: season weekly rows for the load (tss, hours, CTL/ATL/TSB per week); get_activities icu_training_load, icu_rpe, feel per session over the same weeks, earlier vs recent; wellness report daily rows; get_wellness date = today

## Group 7
- Questions: Is training demand appropriate for the current phase?
- Reports: Weekly report, Season report (last 7 days and this 90-day block)

## Group 8
- Questions: Is training stress aligned with my development stage?
- Reports: Summary report, Season report (last 365 days (summary))
- Tools: get_activities, get_power_curves, get_profile
- How: development stage as Montis holds it: season phase (phases/phases_summary: Base, Build, ...), fitness level (CTL over the year in the summary), training history (get_activities back to the first year), power level (Best Efforts' Coggan level from W/kg; Ride rank_positions); load against stage: ACWR band and the Meso ceiling that scales allowed load by phase and CTL band. No training-age field: history is read from the activity dates

## Group 9
- Questions: Is the load trajectory supporting long-term progression?
- Reports: Season report, Summary report (last 365 days (summary))
- Tools: get_activities
- How: icu_training_load, icu_ctl per session over the year
