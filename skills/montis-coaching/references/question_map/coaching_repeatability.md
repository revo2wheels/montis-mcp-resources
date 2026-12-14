# Question map: Repeatability (coaching)

What to read before answering each question of this topic. A report counts whether it is the cached copy or a new run.

## Group 1
- Questions: Is my anaerobic repeatability improving or declining? | Are high-intensity efforts becoming more repeatable? | Is repeatability improving across recent blocks?
- Reports: Season report, Summary report (this block and the one before (summary with dates))
- Tools: get_activities, get_activity, get_power_curves
- How: get_activities with each block's dates (start_date_local, icu_max_wbal_depletion, icu_joules_above_ftp, icu_rolling_w_prime) to find the hard sessions of each block; get_activity for comparable hard sessions from each block, one per call: per interval in order w, j_af, wbal_s, wbal_e (how output and W' balance hold from the first repeat to the last); compare the earlier block's sessions with the recent ones; get_power_curves with both blocks' date ranges in one call

## Group 2
- Questions: Am I recovering W′ between efforts more effectively?
- Period: hard sessions of this 90-day block and the block before
- Tools: get_activities, get_activity
- How: get_activities with each block's dates (icu_max_wbal_depletion, icu_joules_above_ftp) finds the hard sessions; get_activity reads one session per call: each recovery interval's wbal_s and wbal_e (kJ recovered), its t and w (in what time, at what power). 'More effectively' = the same reading from earlier sessions and recent sessions, compared.

## Group 3
- Questions: Are repeated hard efforts maintaining quality? | Am I sustaining power across repeated efforts? | Are intervals degrading across the session or remaining stable? | Is anaerobic strain accumulating across intervals? | Am I able to sustain repeated high-power efforts? | Are intervals maintaining quality across the set?
- Reports: Weekly report (last 7 days)
- Tools: get_activities, get_activity, get_event
- How: weekly report: W' depletion per session (mean/max, moderate/high depletion sessions) and joules above FTP across the week; get_activities: interval_summary, icu_max_wbal_depletion, icu_joules_above_ftp, compliance for every session in one call; get_activity per hard session: work-interval watts in order (fade = last rep against first; spread of rep watts), j_af, wbal_s/wbal_e, hr, dec; get_event on paired_event_id for the planned targets

## Group 4
- Questions: Is W′ depletion happening earlier than expected?
- Reports: Weekly report (last 7 days)
- Tools: get_activity, get_event, get_sport_settings
- How: wbal_s/wbal_e on every interval with its start time give when W' ran down; expected = the planned workout's steps (paired_event_id -> get_event) and the same workout done before; W' size from the activity's icu_w_prime / sport settings; the weekly report's w_prime_divergence_7d sets mean depletion against the engine's expected 0.30 baseline

## Group 5
- Questions: Is high-intensity capacity progressing across recent weeks? | Is high-intensity capacity evolving or stagnating?
- Reports: Season report, Summary report (this block and the one before (summary with dates))
- Tools: get_activities, get_power_curves
- How: get_activities W′ depletion fields (icu_max_wbal_depletion, icu_joules_above_ftp, icu_rolling_w_prime) over both blocks; get_power_curves with two date ranges in one call

## Group 6
- Questions: Am I able to reproduce peak efforts consistently?
- Reports: Season report (last 84 days vs the 84 days before (power curves in the report))
- Tools: get_power_curves, get_activities, get_activity
- How: get_power_curves with several date ranges (e.g. one per month, as Best Efforts does) gives the peak 5s/1m per window in one call, with the activity that set it; season ESPE 5s/1m anchors and delta_percent; within a session: get_activity work-interval watts of the sprint reps in order; interval_summary per session in get_activities

## Group 7
- Questions: Are repeated efforts showing improved resilience? | Are repeated efforts degrading more slowly than before? | Is anaerobic resilience improving across intervals?
- Reports: Season report, Summary report (this block and the one before (summary with dates))
- Tools: get_activities, get_activity, get_power_curves
- How: season report: 90-day W' depletion (mean/max, high depletion sessions) against the 7-day overlay, and ESPE anaerobic/vo2 system_status with delta_percent; for the fade over time: get_activity on the repeats of the same hard workout in both blocks, last rep against first rep and the spread of rep watts (the Progression view's power_fade_pct and consistency); get_power_curves with the two date ranges for 1m/5m

## Group 8
- Questions: Is high-intensity output stabilizing across sessions?
- Reports: Season report (this 90-day block)
- Tools: get_activities
- How: icu_joules_above_ftp, icu_weighted_avg_watts, icu_max_wbal_depletion per session across the block

## Group 9
- Questions: Are hard efforts becoming more controlled?
- Reports: Season report, Summary report (this block and the one before (summary with dates))
- Tools: get_activities, get_activity, get_event
- How: control of hard efforts: rep-to-rep spread and fade of work-interval watts (the Progression view's interval_power_consistency_pct and power_fade_pct), VI per session (steady/stochastic), compliance and rep watts against the planned targets (get_event); compare the same hard workouts in both blocks; season W' depletion 90d vs 7d

## Group 10
- Questions: Is W′ depletion reflecting productive stimulus or excessive strain?
- Reports: Weekly report, Season report (last 7 days and this 90-day block)
- Tools: get_activities
- How: icu_max_wbal_depletion, icu_joules_above_ftp per session

## Group 11
- Questions: Am I recovering capacity between efforts effectively? | Are recovery periods restoring effort capacity effectively?
- Reports: Weekly report (last 7 days)
- Tools: get_activities, get_activity
- How: Each recovery interval of a session shows W′ balance at its start and end: kJ recovered, in what time, at what power. get_activities finds the hard sessions; get_activity reads one session per call.

## Group 12
- Questions: Are maximal efforts becoming easier to reproduce?
- Reports: Season report (last 84 days vs the 84 days before (power curves in the report))
- Tools: get_power_curves, get_activities, get_activity
- How: peaks over time: get_power_curves with date ranges (one per month or block) in one call, season ESPE 5s/1m anchors, delta_percent and anaerobic system_status; 'easier': HR and RPE at those efforts (get_activity interval hr; session_rpe/icu_rpe/feel per session)

## Group 13
- Questions: Is repeatability limiting the quality of hard sessions?
- Reports: Weekly report (last 7 days)
- Tools: get_activities, get_activity, get_event
- How: weekly report: W' depletion per session (mean/max, moderate/high depletion sessions) and joules above FTP across the week; get_activities: interval_summary, icu_max_wbal_depletion, icu_joules_above_ftp, compliance for every session in one call; get_activity per hard session: work-interval watts in order (fade = last rep against first; spread of rep watts), j_af, wbal_s/wbal_e, hr, dec; get_event on paired_event_id for the planned targets; compare with compliance against the planned session for 'quality'

## Group 14
- Questions: Is repeatability supporting consistent intensity work?
- Reports: Weekly report, Season report (last 7 days and this 90-day block)
- Tools: get_activities
- How: icu_max_wbal_depletion, icu_joules_above_ftp, icu_rolling_w_prime per session
