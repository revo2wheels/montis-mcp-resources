# Question map: Neural density (coaching)

What to read before answering each question of this topic. A report counts whether it is the cached copy or a new run.

## Group 1
- Questions: Is my intensity distribution clustered or well distributed? | Is neural load balanced across the week? | Am I stacking intensity too closely together? | Are hard efforts spaced well enough to allow adaptation? | Am I over-concentrating intensity within short windows? | Is the distribution of hard efforts balanced? | Am I accumulating intensity in a productive pattern?
- Reports: Weekly report (last 7 days)
- Tools: get_activities
- How: start_date_local, icu_joules_above_ftp, icu_intensity, icu_zone_times per session to see spacing

## Group 2
- Questions: Are high-intensity sessions accumulating effectively? | Is intensity clustering influencing fatigue levels?
- Reports: Weekly report, Season report (last 7 days and this 90-day block)
- Tools: get_activities
- How: icu_joules_above_ftp, icu_intensity, start_date_local per session

## Group 3
- Questions: Is neural density progressing across recent weeks? | Is neural stimulus consistent across sessions? | Is neural load progressing sustainably? | Is neural load evolving as expected across the block?
- Reports: Weekly report, Season report (last 7 days and this 90-day block)
- Tools: get_activities
- How: same fields over the block, read week by week

## Group 4
- Questions: Am I producing enough high-quality intensity stimulus? | Is neural density sufficient to stimulate progression?
- Reports: Weekly report, Season report (last 7 days and this 90-day block)
- Tools: get_activities, get_calendar
- How: weekly: rolling_joules_above_ftp_7d, high_intensity_days_7d, mean IF; season: high_intensity_sessions_90d, mean IF 90d; each figure is classed against Montis's own bands (high_intensity_days_7d green 0-2, high_intensity_sessions_90d green 8-25); get_activities icu_joules_above_ftp and icu_intensity per session with dates for the spread; get_calendar for the planned hard sessions

## Group 5
- Questions: Is intensity clustering limiting adaptation? | Are high-intensity days supporting progression? | Are intensity sessions reinforcing adaptation or creating instability? | Are intensity sessions driving adaptation or fatigue? | Is the pattern of intensity supporting adaptation?
- Reports: Weekly report, Season report (last 7 days and this 90-day block; adaptation: last 84 days vs the 84 days before (power curves in the report))
- Tools: get_activities
- How: icu_joules_above_ftp, icu_intensity, start_date_local per session; adaptation read from the same reports' ESPE windows (previous vs current); ESPE covers Ride and Run only; other sports: get_power_curves or get_pace_curves without a Montis rating

## Group 6
- Questions: Is neural demand aligned with the current training phase? | Is neural demand appropriate for my current training load?
- Reports: Weekly report, Season report (last 7 days and this 90-day block)

## Group 7
- Questions: Is intensity distribution supporting repeatability?
- Reports: Weekly report, Season report (last 7 days and this 90-day block)
- Tools: get_activities
- How: icu_joules_above_ftp, icu_intensity, start_date_local per session for the pattern; icu_max_wbal_depletion and icu_rolling_w_prime per session for repeatability

## Group 8
- Questions: Are high-intensity efforts spaced optimally?
- Reports: Weekly report, Season report (last 7 days and this 90-day block)
- Tools: get_activities, get_calendar
- How: weekly: rolling_joules_above_ftp_7d, high_intensity_days_7d, mean IF; season: high_intensity_sessions_90d, mean IF 90d; each figure is classed against Montis's own bands (high_intensity_days_7d green 0-2, high_intensity_sessions_90d green 8-25); get_activities icu_joules_above_ftp and icu_intensity per session with dates for the spread; get_calendar for the planned hard sessions; spacing: dates of the hard days (>= 20 kJ above FTP) and rest_days; Montis plan rules put hard sessions on non-consecutive days

## Group 9
- Questions: Is neural load helping build repeatable performance?
- Reports: Weekly report, Season report, Summary report (this block and the one before (summary with dates))
- Tools: get_activities, search_activities
- How: get_activities with each block's dates: start_date_local, icu_joules_above_ftp, icu_intensity, icu_max_wbal_depletion, icu_rolling_w_prime per session; search_activities with `intervals: <ranges> rows: w,wbal_s,wbal_e` finds comparable hard sessions in each block and reads them in one call (the ranges from the efforts asked about, e.g. `intervals: 3-12 x 150-240s at 100-150% power`): w, wbal_s, wbal_e per interval in order; the search covers all history, most recent first (limit up to 20): compare the earlier block's sessions with the recent ones by start_date_local
