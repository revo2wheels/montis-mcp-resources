# Question map: Performance Intelligence (What Next)

What to read before answering each question of this topic. A report counts whether it is the cached copy or a new run.

## Group 1
- Questions: review intensity distribution
- Reports: Weekly report, Season report (last 7 days and this 90-day block)
- Tools: get_activities
- How: icu_zone_times per session for other periods

## Group 2
- Questions: explain polarisation score | explain fatigue trend | explain ACWR meaning
- Reports: Weekly report (last 7 days)
- Tools: search_help, read_help
- How: Help for the meaning, the report for the value

## Group 3
- Questions: explain durability metrics
- Reports: Weekly report, Season report (last 7 days and this 90-day block)
- Tools: search_help, read_help
- How: Help for the meaning, the report for the values

## Group 4
- Questions: assess W prime usage
- Reports: Weekly report, Season report (last 7 days and this 90-day block)
- Tools: get_activities
- How: icu_max_wbal_depletion, icu_joules_above_ftp per session

## Group 5
- Questions: analyze anaerobic repeatability
- Reports: Weekly report, Season report (last 7 days and this 90-day block)
- Tools: get_activities, search_activities
- How: get_activities icu_max_wbal_depletion, icu_joules_above_ftp, icu_rolling_w_prime per session; search_activities with `intervals: <ranges> rows: w,j_af,wbal_s,wbal_e` finds the hard sessions and reads them in one call (the ranges from the efforts asked about, e.g. `intervals: 3-12 x 150-240s at 100-150% power`; it covers all history, most recent first: the period's sessions by start_date_local): w, j_af, wbal_s, wbal_e per interval in order (the repeats inside the session)

## Group 6
- Questions: evaluate heart rate drift
- Reports: Weekly report, Season report (last 7 days and this 90-day block)
- Tools: get_activities, search_activities
- How: decoupling per session; search_activities with `ids: <that session> rows: t,w,spd,hr,dec` for one session's intervals

## Group 7
- Questions: analyze decoupling trends
- Reports: Season report, Summary report (this block and the one before (summary with dates))
- Tools: get_activities
- How: decoupling per session over the period

## Group 8
- Questions: assess efficiency factor
- Reports: Weekly report, Season report (last 7 days and this 90-day block)
- Tools: get_activities, get_power_hr_curve
- How: icu_efficiency_factor per session; get_power_hr_curve with start and end

## Group 9
- Questions: check intensity density
- Reports: Weekly report, Season report (last 7 days and this 90-day block)

## Group 10
- Questions: review high intensity days
- Reports: Weekly report (last 7 days)
- Tools: get_activities
- How: start_date_local, icu_joules_above_ftp, icu_intensity per session
