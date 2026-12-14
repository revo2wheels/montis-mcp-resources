# Question map: Progression (coaching)

What to read before answering each question of this topic. A report counts whether it is the cached copy or a new run.

## Group 1
- Questions: Is my performance trajectory improving or plateauing? | Am I building capacity or maintaining current fitness? | Am I consolidating gains from previous weeks? | Is performance trending upward or stabilizing? | Is progression occurring across the block? | Am I reinforcing adaptations already achieved?
- Reports: Weekly report, Season report (last 84 days vs the 84 days before (power curves in the report))
- Tools: get_power_curves
- How: more than two windows: several date ranges in one call; ESPE covers Ride and Run only; other sports: get_power_curves or get_pace_curves without a Montis rating

## Group 2
- Questions: Is progression visible across recent training blocks? | Is the trajectory of improvement stable? | Is adaptation progressing steadily? | Is the training trajectory accelerating or stabilizing? | Is the progression curve flattening or rising? | Is performance stabilizing at a higher level?
- Reports: Season report, Summary report (this block and the one before (summary with dates))
- Tools: get_power_curves, get_activities
- How: several date ranges in one get_power_curves call; icu_rolling_ftp, icu_rolling_cp per session; ESPE covers Ride and Run only; other sports: get_power_curves or get_pace_curves without a Montis rating

## Group 3
- Questions: Is my performance trend improving across sessions? | Is performance improving under similar stress? | Is progression visible across recent sessions? | Is adaptation visible in session quality?
- Reports: Weekly report, Season report (last 7 days and this 90-day block, earlier part vs recent part)
- Tools: get_activities, get_power_hr_curve
- How: icu_efficiency_factor, decoupling, compliance per session, oldest to newest; get_power_hr_curve once for the earlier part and once for the recent part of the block (start, end, type)

## Group 4
- Questions: Is training stimulus translating into progression? | Is training translating into measurable improvement? | Is my progression continuing despite increased load?
- Reports: Weekly report, Season report (last 84 days vs the 84 days before (power curves in the report); load for the same two windows)
- Tools: get_activities
- How: get_activities with each ESPE window's dates (icu_training_load, moving_time, icu_zone_times) for the load of both windows; the season weekly rows cover the light window (105 days) only, not the earlier ESPE window; ESPE covers Ride and Run only; other sports: get_power_curves or get_pace_curves without a Montis rating

## Group 5
- Questions: Am I reinforcing adaptation or repeating the same stimulus?
- Reports: Weekly report, Season report (last 7 days and this 90-day block)
- Tools: get_activities
- How: icu_zone_times, icu_intensity per session

## Group 6
- Questions: Am I building resilience in performance outputs? | Is performance improving under fatigue?
- Reports: Weekly report, Season report (last 84 days vs the 84 days before (power curves in the report))
- Tools: get_power_curves, get_activities
- How: rides: the report's fatigue_resistance block (state, trend, overall vs previous retention, retention_change_pp, primary_limiter, after_kj) for the last 85 days against the 85 before; older blocks: get_power_curves Ride with date ranges plus -kj0/-kj1; the condition is the athlete's kJ levels in sport settings (Montis lets them set these in Athlete Profile); runs and other sports: durability state and mean decoupling 7d vs 90d, and per-session decoupling

## Group 7
- Questions: Is my trajectory consistent with the training phase?
- Reports: Weekly report, Season report (last 7 days and this 90-day block)

## Group 8
- Questions: Is the trajectory of adaptation sustainable? | Is the current trajectory sustainable long-term?
- Reports: Weekly report, Season report, Summary report (last 365 days (summary))
- Tools: get_power_curves, get_calendar
- How: sustainable = can the load behind the gains be kept up: ACWR and its 0.8-1.3 band, Monotony/Strain, StressTolerance, load_recovery_state, future_forecast (CTL/ATL/TSB ahead, load_trend, fatigue_class) and the planned weeks; set that against the adaptation trend: ESPE adaptation_state, system_status, plateau_detected, durability state; get_power_curves with several date ranges in one call for the curve over the year. No performance projection is needed for this question
