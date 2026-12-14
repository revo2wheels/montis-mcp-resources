# Question map: Adaptation stability (coaching)

What to read before answering each question of this topic. A report counts whether it is the cached copy or a new run.

## Group 1
- Questions: Is the current adaptation stable or fragile? | Is adaptation consolidating across weeks? | Is the current improvement trend reliable?
- Reports: Weekly report, Season report (last 84 days vs the 84 days before (power curves in the report); more windows through date ranges)
- Tools: get_power_curves, get_activities
- How: several date ranges in one get_power_curves call for more than two windows; icu_rolling_cp, icu_rolling_ftp per session over the same period; ESPE covers Ride and Run only; other sports: get_power_curves or get_pace_curves without a Montis rating

## Group 2
- Questions: Is training producing durable improvements? | Is performance stabilizing at a higher level? | Is adaptation reinforcing previous gains? | Is the system adapting steadily or fluctuating? | Is adaptation progressing smoothly? | Are gains consolidating over time? | Is the current progression reinforcing long-term capacity? | Is the current adaptation durable across weeks? | Is the trajectory of development stable?
- Reports: Season report, Summary report (this block and the one before (summary with dates))
- Tools: get_power_curves, get_activities
- How: several date ranges in one get_power_curves call; icu_rolling_cp, icu_rolling_ftp per session

## Group 3
- Questions: Are gains stabilizing across repeated sessions? | Are improvements appearing consistently? | Is the adaptation curve stable across sessions? | Are gains being retained across the week? | Are improvements persisting across repeated efforts? | Are improvements holding under repeated sessions?
- Reports: Weekly report, Season report (last 7 days and this 90-day block)
- Tools: get_activities
- How: icu_efficiency_factor, decoupling per session

## Group 4
- Questions: Is the current progression sustainable? | Is the adaptation trajectory sustainable?
- Reports: Weekly report, Season report, Summary report (last 365 days (summary))
- Tools: get_power_curves, get_calendar
- How: sustainable = can the load behind the gains be kept up: ACWR and its 0.8-1.3 band, Monotony/Strain, StressTolerance, load_recovery_state, future_forecast (CTL/ATL/TSB ahead, load_trend, fatigue_class) and the planned weeks; set that against the adaptation trend: ESPE adaptation_state, system_status, plateau_detected, durability state; get_power_curves with several date ranges in one call for the curve over the year. No performance projection is needed for this question

## Group 5
- Questions: Are improvements resilient under fatigue? | Are gains persisting despite accumulated fatigue?
- Reports: Weekly report, Season report (last 84 days vs the 84 days before (power curves in the report))
- Tools: get_power_curves, get_activities
- How: rides: the report's fatigue_resistance block (state, trend, overall vs previous retention, retention_change_pp, primary_limiter, after_kj) for the last 85 days against the 85 before; older blocks: get_power_curves Ride with date ranges plus -kj0/-kj1; the condition is the athlete's kJ levels in sport settings (Montis lets them set these in Athlete Profile); runs and other sports: durability state and mean decoupling 7d vs 90d, and per-session decoupling

## Group 6
- Questions: Are improvements resilient under training stress? | Is adaptation stable under higher workloads?
- Reports: Weekly report, Season report (weekly rows of the last 105 days (season); last 84 days vs the 84 days before (power curves in the report))
- Tools: get_activities
- How: season weekly rows to find the higher-load weeks; get_activities icu_training_load, icu_efficiency_factor, decoupling per session in those weeks and in the lower-load weeks; the reports' ESPE windows; ESPE covers Ride and Run only; other sports: get_power_curves or get_pace_curves without a Montis rating

## Group 7
- Questions: Is development occurring across multiple systems?
- Reports: Weekly report, Season report (last 84 days vs the 84 days before (power curves in the report))
- How: ESPE covers Ride and Run only; other sports: get_power_curves or get_pace_curves without a Montis rating
